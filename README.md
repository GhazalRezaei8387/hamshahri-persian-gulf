# Hamshahri Persian Gulf News Dataset

## Project Overview

A Python-based web scraping and crawling project developed to collect news articles from the Persian Gulf section of Hamshahri Online.

The project automatically crawls the news archive, extracts article information, and exports the collected data into JSON and Excel formats.

## Data Source

- **Website:** [Hamshahri Online](https://www.hamshahrionline.ir/)
- **Category:** World → Persian Gulf
- **Category URL:** https://www.hamshahrionline.ir/service/world/persiangulf

## Dataset Information

A total of **451 unique news articles** were successfully collected from the available archive.

The dataset contains the following fields:

| Field | Description |
|---|---|
| `title` | News article title |
| `content` | News article text |
| `tags` | Article tags |
| `published_at` | Publication date and time |
| `url` | Original article URL |

## Project Structure

```text
hamshahri-persian-gulf/
│
├── data/
│   └── processed/
│       ├── hamshahri_persian_gulf.json
│       └── hamshahri_persian_gulf.xlsx
│
├── reports/
│
├── src/
│   ├── __init__.py
│   ├── crawler.py
│   ├── scraper.py
│   └── exporter.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas
- OpenPyXL

## Installation

Clone the repository:

```bash
git clone git@github.com:GhazalRezaei8387/hamshahri-persian-gulf.git
cd hamshahri-persian-gulf
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script:

```bash
python main.py
```

The program will:

1. Crawl the Persian Gulf news archive.
2. Collect unique news article URLs.
3. Extract article titles, content, tags, publication dates, and URLs.
4. Export the collected data into JSON and Excel files.

## Output Files

The generated datasets are saved in:

```text
data/processed/
```

- `hamshahri_persian_gulf.json`
- `hamshahri_persian_gulf.xlsx`

## Data Validation

The collected dataset was validated with the following results:

| Validation | Result |
|---|---:|
| Total records | 451 |
| Missing titles | 0 |
| Missing content | 0 |
| Missing tags | 0 |
| Missing publication dates | 0 |
| Missing URLs | 0 |
| Duplicate URLs | 0 |

## Project Status

**Completed:** News crawling, article scraping, data extraction, and JSON/Excel export.
