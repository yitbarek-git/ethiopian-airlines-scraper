from flask import Flask, jsonify
from playwright.sync_api import sync_playwright
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Scraper is live! Go to /scrape to get the data."

@app.route('/scrape')
def scrape_flights():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True) 
            page = browser.new_page()
            
            print("Loading page...")
            page.goto("https://www.ethiopianairlines.com/en-et/", wait_until="networkidle")

            # We found this exact data-test attribute in your screenshot!
            page.wait_for_selector('div[data-test="card-container"]', timeout=15000)

            flights_data = []
            
            # Find all the card containers
            cards = page.query_selector_all('div[data-test="card-container"]')

            print(f"Found {len(cards)} flight cards!")

            for card in cards:
                try:
                    # 1. Get the origin (we saw data-test="origin-text" in your screenshot)
                    origin_element = card.query_selector('[data-test="origin-text"]')
                    origin = origin_element.inner_text() if origin_element else "Unknown Origin"

                    # 2. Get the full text of the card to extract the rest easily
                    card_text = card.inner_text()
                    lines = [line.strip() for line in card_text.split('\n') if line.strip()]

                    # The first line usually looks like: "Addis Ababa (ADD) to Dubai (DXB)"
                    route = lines[0] if len(lines) > 0 else "Unknown Route"
                    
                    # Find the line that contains "ETB" for the price
                    price = "Unknown Price"
                    for line in lines:
                        if "ETB" in line:
                            price = line
                            break

                    # Find the line that looks like a date (contains "-" or "Jan", "Feb", etc.)
                    date = "Unknown Date"
                    for line in lines:
                        if "-" in line and ("2026" in line or "2027" in line or "2025" in line):
                            date = line
                            break

                    flights_data.append({
                        "route": route,
                        "dates": date,
                        "price": price
                    })
                except Exception as e:
                    print(f"Error scraping a card: {e}")
                    continue

            browser.close()
            return jsonify(flights_data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)