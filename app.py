import os
from flask import Flask, jsonify, render_template
from playwright.sync_api import sync_playwright

app = Flask(__name__)


# Route 1: Serves the styled HTML page immediately
@app.route('/')
def home():
  return render_template('index.html')


# Route 2: Scrapes the data and returns JSON for the webpage to load
@app.route('/api/flights')
def scrape_flights():
  try:
    with sync_playwright() as p:
      browser = p.chromium.launch(
    headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"]
)
      page = browser.new_page()
      page.goto('https://www.ethiopianairlines.com/en-et/', wait_until='networkidle')
      page.wait_for_selector('div[data-test="card-container"]', timeout=15000)

      flights_data = []
      cards = page.query_selector_all('div[data-test="card-container"]')

      for card in cards:
        try:
          card_text = card.inner_text()
          lines = [
              line.strip() for line in card_text.split('\n') if line.strip()
          ]

          route = lines[0] if len(lines) > 0 else 'Unknown Route'

          price = 'Unknown Price'
          for line in lines:
            if 'ETB' in line:
              price = line
              break

          date = 'Unknown Date'
          for line in lines:
            if '-' in line and (
                '2026' in line or '2027' in line or '2025' in line
            ):
              date = line
              break

          flights_data.append({'route': route, 'dates': date, 'price': price})
        except Exception as e:
          print(f'Error scraping a card: {e}')
          continue

      browser.close()
      return jsonify(flights_data)

  except Exception as e:
    return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
  port = int(os.environ.get('PORT', 5000))
  app.run(host='0.0.0.0', port=port, debug=True)
