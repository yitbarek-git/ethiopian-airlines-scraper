# ✈️ Ethiopian Airlines Flight Scraper

\<p align="center">
&#x20; \<strong>A Python-powered web scraper for extracting Ethiopian Airlines flight routes, dates, and prices.\</strong>
&#x20; \<br />
&#x20; Automate flight data collection with Flask and Playwright.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python" />
&#x20; \<img src="[https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white](https://img.shields.io/badge/Flask-000000?style=for-the-badge\&logo=flask\&logoColor=white)" alt="Flask" />
&#x20; \<img src="[https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge\&logo=playwright\&logoColor=white)" alt="Playwright" />
&#x20; \<img src="[https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white](https://img.shields.io/badge/JSON-000000?style=for-the-badge\&logo=json\&logoColor=white)" alt="JSON" />
\</p>

---

## 📌 Overview

Why manually check flight prices when you can automate the process?

**Ethiopian Airlines Flight Scraper** is a Python-based web scraping project that uses Playwright to collect publicly displayed flight information from the [Ethiopian Airlines website](https://www.ethiopianairlines.com/).

It launches a headless Chromium browser, loads the website, extracts flight information, and returns the collected data in JSON format.

The project also saves the results locally as `flights.json`, making the data easier to reuse in other applications.

## ✨ Features

- **Dynamic Web Scraping:** Uses Playwright to interact with JavaScript-rendered web pages.
- **Headless Browser:** Runs Chromium in the background without opening a visible browser window.
- **Flight Information Extraction:** Collects route, date, and price information from displayed flight cards.
- **Flask API:** Provides HTTP endpoints for accessing scraped data.
- **JSON Export:** Automatically saves extracted information to `flights.json`.
- **Text Cleaning:** Handles non-breaking spaces (`\u00a0`) to improve data readability.

## 🛠️ Technologies

| Technology | Purpose                             |
| :--------- | :---------------------------------- |
| Python     | Main programming language           |
| Flask      | API and web server                  |
| Playwright | Browser automation and web scraping |
| Chromium   | Headless browser                    |
| JSON       | Data storage and API response       |

## 📂 Project Structure

```text
ethiopian-airlines-scraper/
│
├── app.py              # Flask application and scraper logic
├── requirements.txt    # Python dependencies
├── flights.json        # Generated flight data (created after scraping)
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

The Flask development server will start at:

```text
http://127.0.0.1:5000
```

## 🔗 API Endpoints

The application provides the following endpoints:

| Method | Endpoint  | Description                                      |
| :----- | :-------- | :----------------------------------------------- |
| GET    | `/`       | Displays the application status                  |
| GET    | `/scrape` | Scrapes flight information and returns JSON data |

### Check application status

Open:

```text
http://127.0.0.1:5000/
```

Expected response:

```text
Scraper is live! Go to /scrape to get the data.
```

### Scrape flight information

Open:

```text
http://127.0.0.1:5000/scrape
```

The application will launch Chromium, collect the available flight information, save the results to `flights.json`, and return the data as JSON.

### Example JSON Response

```json
[
    {
        "route": "Addis Ababa to Nairobi",
        "dates": "2026-12-15",
        "price": "ETB 25,000"
    }
]
```

*This is an illustrative example. Actual routes, dates, and prices depend on the information displayed on the website.*

## ⚙️ How It Works

The scraper follows a straightforward workflow:

1. **Launches Chromium:** Playwright starts a headless browser.
2. **Loads the Website:** Navigates to the Ethiopian Airlines website.
3. **Finds Flight Cards:** Locates elements containing flight information.
4. **Extracts Data:** Reads routes, dates, and prices from each card.
5. **Cleans Text:** Replaces unwanted Unicode spacing for cleaner output.
6. **Exports Results:** Saves the collected information to `flights.json`.
7. **Returns JSON:** Flask sends the extracted data as an HTTP response.

## ⚠️ Limitations

- The scraper depends on the current HTML structure of the Ethiopian Airlines website.
- Website redesigns or changes to element selectors may require code updates.
- Flight availability and prices can change at any time.
- The scraper does not book flights or guarantee price accuracy.
- Website loading times and anti-automation protections may affect execution.
- The extracted information depends on the flight cards available on the loaded page.

## 🔮 Future Improvements

Potential improvements include:

- Search flights using custom origin and destination parameters.
- Filter flights by date and price.
- Schedule automatic scraping.
- Store historical flight prices in a database.
- Build a frontend dashboard for displaying flight information.
- Integrate price-change notifications through Telegram.

## 👨‍💻 Author

\<p align="center">   \<strong>Yitbarek K.\</strong>   \<br />   Software Engineering Student | Full-Stack Developer | Content Creator   \<br />\<br />   \<a href="[https://github.com/yitbarek-git](https://github.com/yitbarek-git)">     \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" alt="GitHub Profile" />   \</a>   \<a href="[https://www.linkedin.com/in/yitbarekk/](https://www.linkedin.com/in/yitbarekk/)">     \<img src="[https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)" alt="LinkedIn Profile" />   \</a> \</p>

---

## 📄 Disclaimer

This project is intended for educational and personal research purposes.

It is an independent project and is not affiliated with, endorsed by, or officially connected to Ethiopian Airlines.

Please respect the website's terms of use, applicable policies, and scraping restrictions when using this project.

---

\<p align="center">
&#x20; \<strong>Built with Python, curiosity, and a little automation. ✈️\</strong>
\</p>
