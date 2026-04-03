# Web Scraper — Quotes

A Python web scraper that collects all 100 quotes from
[quotes.toscrape.com](https://quotes.toscrape.com) across all 10 pages.
Results can be filtered by tag or author and saved as JSON or CSV.

---

## ⚠️ Ethical Scraping Notice

Always scrape responsibly:

- This project targets `quotes.toscrape.com` — a site built specifically for scraping practice
- Before scraping any real site, check its `robots.txt` (e.g. `https://example.com/robots.txt`)
- The script includes a 1-second delay between page requests — never remove this
- Do not use this script on sites that prohibit scraping in their Terms of Service

---

## Example Output

```
Scraping page 1... (https://quotes.toscrape.com/)
Scraping page 2... (https://quotes.toscrape.com/page/2/)
...
Scraping page 10... (https://quotes.toscrape.com/page/10/)

Successfully scraped 100 quotes!

Filter options:
1) Filter by tag
2) Filter by author
3) No filter — keep all quotes
Choice: 1
Enter tag: humor
Found 4 quotes with tag 'humor'.

How would you like to save the data?
1) JSON
2) CSV
3) Both
Choice: 3
Saved to output/quotes.json and output/quotes.csv
```

---

## Requirements

- Python 3.7+
- `requests`
- `beautifulsoup4`

---

## Setup & Run

**1. Install dependencies**

```bash
pip install requests beautifulsoup4
```

Or with the requirements file:

```bash
pip install -r requirements.txt
```

**2. Run the scraper**

```bash
python scraper.py
```

No API key or `.env` file needed — this project scrapes a public website directly.

---

## Project Structure

```
web_scraper/
│
├── scraper.py          # Fetching, parsing, filtering, and main menu
├── storage.py          # Save to JSON and CSV
├── requirements.txt    # Dependencies
│
└── output/             # Auto-created when you save
    ├── quotes.json
    └── quotes.csv
```

---

## Output Format

### JSON (`quotes.json`)

```json
[
    {
        "text": "\u201cThe world as we have created it...\u201d",
        "author": "Albert Einstein",
        "tags": ["change", "deep-thoughts", "thinking"]
    }
]
```

### CSV (`quotes.csv`)

```
text,author,tags
"The world as we have created it...",Albert Einstein,"change, deep-thoughts, thinking"
```

Tags are stored as a comma-separated string in CSV since cells can't hold a list.

---

## Filter Options

| Filter     | How it works                                                      |
|------------|-------------------------------------------------------------------|
| By tag     | Case-insensitive match — `Life` and `life` return the same result |
| By author  | Partial match — `einstein` matches `Albert Einstein`              |
| No filter  | All 100 scraped quotes are saved                                  |

If a filter returns no results, the script keeps all quotes instead of saving an empty file.

---

## Error Handling

| Situation               | What happens                                           |
|-------------------------|--------------------------------------------------------|
| No internet connection  | Prints a connection error and stops cleanly            |
| Request times out       | Times out after 5 seconds with a clear message         |
| Page returns 404        | Prints a not-found message and stops pagination        |
| Page returns 403        | Warns that the site may be blocking the scraper        |
| Empty page returned     | Stops pagination instead of looping forever            |
| Broken next-page link   | Handled safely — stops instead of crashing             |
| No quotes scraped       | Exits with a clear message before trying to save       |

---

## Limitations

- Only scrapes `quotes.toscrape.com` — not configurable for other sites without code changes
- No deduplication — if the same quote appears on multiple pages it will be saved twice (this doesn't happen on the target site but could matter for other targets)
- Filter is applied after scraping — all 10 pages are always fetched even if you only want 5 quotes
- No resume capability — if the scraper stops halfway through, it starts over from page 1

---

## Possible Future Improvements

These are real gaps in the current version, not just nice-to-haves:

- **Author filter in one step** — right now you scrape everything first, then filter. A smarter version could stop early once it has enough results
- **Retry logic** — if a page fails to load, the scraper gives up immediately. Adding 2-3 retries with a backoff delay would make it much more resilient
- **Progress bar** — using the `tqdm` library to show a progress bar instead of plain print statements is a small change that makes it feel much more polished
- **Configurable target URL** — accept the base URL as a command-line argument so the scraper isn't hardcoded to one site
- **Deduplication** — track seen quote texts and skip duplicates when extending `all_quotes`
- **Logging to file** — write scrape activity to a `.log` file instead of just printing to terminal, so you have a record of what happened
- **Search within saved data** — instead of re-scraping every time, load a saved JSON file and filter from that

---

## .gitignore

```
output/
__pycache__/
```

No need to push scraped data to GitHub.

---

## License

This project is open source and free to use under the MIT License.

---

## Author

Built as a beginner Python project to practice HTTP requests,
HTML parsing with BeautifulSoup, pagination, and file I/O.
