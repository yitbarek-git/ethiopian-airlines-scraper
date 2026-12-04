import json
import os
from flask import Flask, jsonify, render_template
from playwright.sync_api import sync_playwright

app = Flask(__name__)


@app.route('/')
def home():
  return render_template('index.html')


@app.route('/api/flights')
def scrape_flights():
  try:
    with sync_playwright() as p:
      # 1. Launch with low-memory & anti-detection flags
      browser = p.chromium.launch(
          headless=True,
          args=[
              '--no-sandbox',
              '--disable-dev-shm-usage',
              '--disable-blink-features=AutomationControlled',
          ],
      )

      # 2. Pretend to be a real Windows Chrome user in Addis Ababa
      context = browser.new_context(
          user_agent=(
              'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
              ' (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
          ),
          viewport={'width': 1280, 'height': 800},
          locale='en-ET',
      )
      page = context.new_page()

      # 3. Use 'domcontentloaded' (much faster on Render's 0.1 CPU than 'networkidle')
      page.goto(
          'https://ethiopianairlines.com',
          wait_until='domcontentloaded',
          timeout=30000,
      )

      # 4. Wait up to 30 seconds for the flight cards to render
      page.wait_for_selector('div[data-test="card-container"]', timeout=30000)

      flights_data = []
      cards = page.query_selector_all('div[data-test="card-container"]')

      for card in cards:
        try:
          card_text = card.inner_text()
          lines = [
              line.strip() for line in card_text.split('\n') if line.strip()
          ]

          if len(lines) >= 2 and lines[0].endswith('to'):
            route = f'{lines[0]} {lines[1]}'
          else:
            route = lines[0] if len(lines) > 0 else 'Unknown Route'

          price = next(
              (line for line in lines if 'ETB' in line or 'USD' in line),
              'Unknown Price',
          )
          date = next(
              (
                  line
                  for line in lines
                  if '-' in line and ('2026' in line or '2027' in line)
              ),
              'Unknown Date',
          )

          flights_data.append({'route': route, 'dates': date, 'price': price})
        except Exception as e:
          print(f'Error scraping a card: {e}')
          continue

      browser.close()

      # Save fresh results to flights.json as a backup
      if flights_data:
        with open('flights.json', 'w', encoding='utf-8') as f:
          json.dump(flights_data, f, indent=2)
        return jsonify(flights_data)

  except Exception as e:
    print(f'Live scrape failed ({e}), falling back to cached flights.json...')
    # 5. Fallback: If Ethiopian Airlines blocks Render's US IP, serve flights.json
    if os.path.exists('flights.json'):
      with open('flights.json', 'r', encoding='utf-8') as f:
        return jsonify(json.load(f))
    return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
  port = int(os.environ.get('PORT', 5000))
  app.run(host='0.0.0.0', port=port)
