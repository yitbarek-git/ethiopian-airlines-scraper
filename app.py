
from flask import Flask, jsonify
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError
import os
import json

app = Flask(__name__)

URL = "https://www.ethiopianairlines.com/en-et/"
SELECTOR = 'div[data-test="card-container"]'


@app.route('/')
def home():
    return jsonify({
        "status": "running",
        "message": "Ethiopian Airlines scraper is live.",
        "endpoint": "/scrape"
    })


@app.route('/scrape')
def scrape_flights():

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)

            try:
                page = browser.new_page()
                page.set_default_timeout(15000)

                print("Loading Ethiopian Airlines website...")

                response = page.goto(
                    URL,
                    wait_until="commit",
                    timeout=30000
                )

                if response and response.status >= 400:
                    return jsonify({
                        "error": "Airline website returned an unsuccessful response.",
                        "status_code": response.status
                    }), 502

                print("Waiting for flight cards...")

                try:
                    page.wait_for_selector(
                        SELECTOR,
                        state="attached",
                        timeout=20000
                    )

                except PlaywrightTimeoutError:
                    print("No flight cards found.")
                    print("Page title:", page.title())
                    print("Page URL:", page.url)
                    print("Page content:", page.locator("body").inner_text()[:2000])

                    return jsonify({
                        "error": "No flight cards found.",
                        "message": "The airline website may have changed its structure or does not display flight cards."
                    }), 404

                cards = page.locator(SELECTOR)
                flights_data = []

                print(f"Found {cards.count()} flight cards.")

                for index in range(cards.count()):

                    try:
                        card_text = cards.nth(index).inner_text()

                        lines = [
                            line.strip()
                            for line in card_text.splitlines()
                            if line.strip()
                        ]

                        if not lines:
                            continue

                        origin = lines[0]
                        destination = lines[1] if len(lines) > 1 else ""

                        if origin.lower().endswith("to") and destination:
                            route = f"{origin} {destination}"
                        elif destination:
                            route = f"{origin} to {destination}"
                        else:
                            route = origin

                        route = route.replace(")to", ") to")

                        price = next(
                            (
                                line.replace('\u00a0', ' ')
                                for line in lines
                                if "ETB" in line.upper()
                            ),
                            None
                        )

                        date = next(
                            (
                                line
                                for line in lines
                                if "-" in line and "202" in line
                            ),
                            None
                        )

                        flights_data.append({
                            "route": route,
                            "dates": date,
                            "price": price
                        })

                    except Exception as e:
                        print(f"Skipping card {index}: {e}")

                if not flights_data:
                    return jsonify({
                        "error": "Flight cards found, but no usable flight data was extracted."
                    }), 422

                with open("flights.json", "w", encoding="utf-8") as file:
                    json.dump(
                        flights_data,
                        file,
                        indent=4,
                        ensure_ascii=False
                    )

                return jsonify({
                    "count": len(flights_data),
                    "flights": flights_data
                }), 200

            finally:
                browser.close()

    except PlaywrightTimeoutError as e:
        print("Browser timeout:", e)

        return jsonify({
            "error": "The airline website took too long to respond."
        }), 504

    except Exception as e:
        print("Scraping error:", e)

        return jsonify({
            "error": "Scraping failed.",
            "details": str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
