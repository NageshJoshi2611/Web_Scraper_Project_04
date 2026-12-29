# Web Scraper for Headlines & Quotes

InternCircle Project 04 | Python Programming

## Overview
A Python scraper that collects public quotes, authors and tags from the practice website https://quotes.toscrape.com/ and saves them as JSON and readable text.

## Features
- HTTP requests with a descriptive User-Agent and 10-second timeout
- BeautifulSoup CSS selectors and pagination
- One-second delay between pages; only the practice site is requested
- Handles request errors and missing quote fields
- JSON and text export, total quotes, most quoted author and most common tag

## Setup (Windows / VS Code)
Install Python 3.10 or newer and select Add Python to PATH during installation. Open this folder in VS Code, then open Terminal > New Terminal.

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scraper.py
```

If `python` is not recognized, install Python from https://www.python.org/downloads/ and restart VS Code. If the `py` launcher is available, `py -3 -m venv .venv` is an alternative to the venv command.

## Output
Running the program creates `quotes.json` and `quotes.txt` in the current folder. Internet access is required. Inspect these files and the terminal summary after running.

## Source and scraping rules
The source is https://quotes.toscrape.com/, a website designed for scraping practice. The project only requests public quote pages, follows the site's Next link, and waits one second between requests. It does not collect private data or access login pages. Review the terms and robots.txt before scraping other sites.

## HTML selectors
`div.quote` contains a quote; `span.text` holds the text, `small.author` the author, `a.tag` the tags, and `li.next a` the next page link.

## Submission
Run the program first, then upload the source, README, requirements, source note and generated output files to a public GitHub repository. Submit the repository URL in InternCircle My Tasks. Review and understand the code before submitting.
