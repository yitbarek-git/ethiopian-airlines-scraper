from flask import Flask, jsonify
from playwright.sync_api import sync_playwright
import os
import json 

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

            page.wait_for_selector('div[data-test="card-container"]', timeout=15000)
            flights_data = []
            cards = page.query_selector_all('div[data-test="card-container"]')

            print(f"Found {len(cards)} flight cards!")

            for card in cards:
                try:
                    card_text = card.inner_text()
                    lines = [line.strip() for line in card_text.split('\n') if line.strip()]

                    # --- FIXING THE ROUTE EXTRACTION ---
                    origin = lines[0] if len(lines) > 0 else "Unknown Origin"
                    destination = lines[1] if len(lines) > 1 else ""
                    
                    if origin.endswith("to") and destination:
                        route = f"{origin} {destination}"
                    else:
                        route = origin
                    
                    route = route.replace(")to", ") to")
                    
                    # --- EXTRACT PRICE AND DATE ---
                    price = "Unknown Price"
                    for line in lines:
                        if "ETB" in line:
                            # THE FIX IS HERE: Added the second argument ' ' (a normal space)
                            price = line.replace('\u00a0', ' ')
                            break

                    date = "Unknown Date"
                    for line in lines:
                        if "-" in line and ("202" in line):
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

            # --- SAVE TO JSON FILE ---
            with open('flights.json', 'w', encoding='utf-8') as f:
                json.dump(flights_data, f, indent=4)
            
            # Now return the data to the browser
            return jsonify(flights_data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)