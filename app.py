import json
import os
import time
from flask import Flask, jsonify, render_template
from playwright.sync_api import sync_playwright

app = Flask(__name__)

# In-memory cache (stores data for 1 hour = 3600 seconds)
CACHE_DURATION = 3600
cache = {'data': None, 'timestamp': 0}


@app.route('/')
def home():
  return render_template('index.html')


@app.route('/api/flights')
def scrape_flights():
  current_time = time.time()

  # 1. FAST PATH: Return cached flights immediately if less than 1 hour old
  if cache['data'] and (current_time - cache['timestamp'] < CACHE_DURATION):
    print('Serving from fast memory cache!')
    return jsonify(cache['data'])

  try:
    with sync_playwright() as p:
      browser = p.chromium.launch(
          headless=True,
          args=[
              '--no-sandbox',
              '--disable-dev-shm-usage',
              '--disable-blink-features=AutomationControlled',
          ],
      )

      context = browser.new_context(
          user_agent=(
              'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
              ' (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
          ),
          viewport={'width': 1280, 'height': 800},
          locale='en-ET',
      )
      page = context.new_page()

      # 2. SPEED BOOST: Block images, CSS, and fonts so the page loads 3x faster
      page.route(
          '**/*',
          lambda route: route.abort()
          if route.request.resource_type in ['image', 'stylesheet', 'font', 'media']
          else route.continue_(),
      )

      page.goto(
          'https://ethiopianairlines.com',
          wait_until='domcontentloaded',
          timeout=30000,
      )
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
        except Exception:
          continue

      browser.close()

      if flights_data:
        # Update both memory cache and backup file
        cache['data'] = flights_data
        cache['timestamp'] = current_time
        with open('flights.json', 'w', encoding='utf-8') as f:
          json.dump(flights_data, f, indent=2)
        return jsonify(flights_data)

  except Exception as e:
    print(f'Scrape failed ({e}), using backup...')
    if os.path.exists('flights.json'):
      with open('flights.json', 'r', encoding='utf-8') as f:
        return jsonify(json.load(f))
    return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
  port = int(os.environ.get('PORT', 5000))
  app.run(host='0.0.0.0', port=port)
