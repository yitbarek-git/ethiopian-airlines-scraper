# ✈️ Ethiopian Airlines Flight Scraper

<p align="center">
  <strong>A Python-powered web scraper and live dashboard for extracting Ethiopian Airlines flight routes, dates, and prices.</strong>
  <br />
  Automate flight data collection with Flask, Playwright, and an HTML/CSS frontend.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white" alt="Playwright" />
  <img src="https://shields.io" alt="HTML5" />
  <img src="https://shields.io" alt="CSS3" />
</p>

---

## 📌 Overview

Why manually check flight prices when you can automate the process?

**Ethiopian Airlines Flight Scraper** is a Python-based web scraping project and web dashboard that uses Playwright to collect publicly displayed flight deals from the [Ethiopian Airlines website](https://www.ethiopianairlines.com/).

It launches a headless Chromium browser, extracts flight routes, dates, and fares, saves the results locally as `flights.json`, and displays them in a responsive HTML/CSS interface.

## ✨ Features

- **Dynamic Web Scraping:** Uses Playwright to interact with JavaScript-rendered web pages.
- **Headless Browser:** Runs Chromium in the background without opening a visible browser window.
- **Responsive Web Dashboard:** Renders scraped flight deals in a styled HTML/CSS card grid.
- **Flight Information Extraction:** Collects route, date, and price information from displayed flight cards.
- **Flask API & JSON Export:** Provides HTTP endpoints and saves extracted data to `flights.json`.
- **Cloud-Ready Deployment:** Configured with `render.yaml` and `Procfile` for deployment on Render.

## 🛠️ Technologies

| Technology | Purpose                             |
| :--------- | :---------------------------------- |
| Python     | Main programming language           |
| Flask      | Web server, template rendering, API |
| Playwright | Browser automation and web scraping |
| HTML / CSS | Responsive frontend dashboard       |
| JSON       | Data storage and API response       |

## 📂 Project Structure

```text
ethiopian-airlines-scraper/
│
├── templates/
│   └── index.html      # Styled HTML & CSS flight dashboard
├── app.py              # Flask application and scraper logic
├── flights.json        # Generated flight data (created after scraping)
├── requirements.txt    # Python dependencies
├── Procfile            # Process file for cloud deployment
├── render.yaml         # Render deployment configuration
└── README.md           # Project documentation
```

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

- Python 3.9 or later
- pip (Python package installer)
- Internet connection

### 1. Clone the repository

```bash
git clone https://github.com/yitbarek-git/ethiopian-airlines-scraper.git
```

### 2. Navigate into the project

```bash
cd ethiopian-airlines-scraper
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Chromium

```bash
playwright install chromium
```

### 5. Start the application

```bash
python app.py
```

Open your browser and visit: `http://127.0.0.1:5000`

## 🔗 Routes & API Endpoints

| Method | Endpoint       | Description                                               |
| :----- | :------------- | :-------------------------------------------------------- |
| GET    | `/`            | Renders the styled HTML/CSS flight deals dashboard        |
| GET    | `/api/flights` | Scrapes live flight cards and returns the data as JSON    |

*(Note: Update the endpoint table above if you kept `/scrape` instead of `/api/flights` in your `app.py`.)*

### Example JSON Response

```json
[
    {
        "route": "Addis Ababa (ADD) to Nairobi (NBO)",
        "dates": "Dec 8, 2026 - Dec 13, 2026",
        "price": "ETB 115,934"
    }
]
```

*This is an illustrative example. Actual routes, dates, and prices depend on the information displayed on the website.*

## ⚙️ How It Works

1. **Serves the Frontend:** Flask renders `templates/index.html` immediately on page load.
2. **Launches Chromium:** Playwright starts a headless browser in the background.
3. **Loads the Website:** Navigates to the Ethiopian Airlines website and waits for flight cards (`div[data-test="card-container"]`).
4. **Extracts & Cleans Data:** Reads routes, dates, and prices from each card and cleans spacing.
5. **Exports & Displays:** Saves results to `flights.json` and dynamically populates the CSS grid cards.

## ⚠️ Limitations

- The scraper depends on the current HTML structure of the Ethiopian Airlines website.
- Website redesigns or changes to element selectors may require code updates.
- Flight availability and prices can change at any time.
- The scraper does not book flights or guarantee price accuracy.
- Website loading times and anti-automation protections may affect execution.

## 🔮 Future Improvements

- Search flights using custom origin and destination parameters.
- Filter flights by date, cabin class, and maximum price.
- Schedule automatic scraping with background jobs.
- Store historical flight prices in a database.
- Integrate price-change notifications through Telegram.

## 👨‍💻 Author

<p align="center">
  <strong>Yitbarek K.</strong>
  <br />
  Software Engineering Student | Full-Stack Developer | Content Creator
  <br /><br />
  <a href="https://github.com/yitbarek-git">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Profile" />
  </a>
  <a href="https://www.linkedin.com/in/yitbarekk/">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn Profile" />
  </a>
</p>

---

## 📄 Disclaimer

This project is intended for educational and personal research purposes.

It is an independent project and is not affiliated with, endorsed by, or officially connected to Ethiopian Airlines.

Please respect the website's terms of use, applicable policies, and scraping restrictions when using this project.

---

<p align="center">
  <strong>Built with Python, curiosity, and a little automation. ✈️</strong>
</p>
