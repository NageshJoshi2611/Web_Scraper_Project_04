"""Collect public quotes from the Quotes to Scrape practice website."""
import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE = 'https://quotes.toscrape.com/'
HEADERS = {'User-Agent': 'InternCircle-Student-Quotes-Learning/1.0'}
SELECTORS = {'quote': 'div.quote', 'text': 'span.text',
             'author': 'small.author', 'tag': 'a.tag', 'next': 'li.next a'}


def extract_quotes(html):
    soup = BeautifulSoup(html, 'html.parser')
    records = []
    for block in soup.select(SELECTORS['quote']):
        text = block.select_one(SELECTORS['text'])
        author = block.select_one(SELECTORS['author'])
        if text is None or author is None:
            continue
        records.append({'text': text.get_text(strip=True),
                        'author': author.get_text(strip=True),
                        'tags': [tag.get_text(strip=True) for tag in block.select(SELECTORS['tag'])]})
    link = soup.select_one(SELECTORS['next'])
    return records, link.get('href') if link else None


def scrape():
    url = BASE
    records = []
    visited = set()
    with requests.Session() as session:
        session.headers.update(HEADERS)
        while url and url not in visited:
            # Keep all requests on the designated practice site.
            if not url.startswith(BASE):
                raise ValueError('Next link points outside the practice site.')
            visited.add(url)
            response = session.get(url, timeout=10, allow_redirects=False)
            response.raise_for_status()
            if response.status_code != 200:
                raise ValueError(f'Unexpected HTTP status: {response.status_code}')
            page, next_link = extract_quotes(response.text)
            records.extend(page)
            print(f'Page {len(visited)}: {len(page)} quotes')
            url = urljoin(url, next_link) if next_link else None
            if url:
                time.sleep(1)
    return records


def save_results(records):
    with open('quotes.json', 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    with open('quotes.txt', 'w', encoding='utf-8') as f:
        for i, quote in enumerate(records, 1):
            f.write(f"{i}. {quote['text']}\nAuthor: {quote['author']}\n")
            f.write(f"Tags: {', '.join(quote['tags'])}\n\n")


def report(records):
    print(f'\nTotal quotes: {len(records)}')
    authors = Counter(q['author'] for q in records)
    tags = Counter(tag for q in records for tag in q['tags'])
    if authors:
        name, count = authors.most_common(1)[0]
        print(f'Most quoted author: {name} ({count})')
    if tags:
        name, count = tags.most_common(1)[0]
        print(f'Most common tag: {name} ({count})')


def main():
    try:
        records = scrape()
        if not records:
            print('No quotes found. Check the website selectors.')
            return
        save_results(records)
        report(records)
        print('Saved quotes.json and quotes.txt')
    except (requests.RequestException, ValueError, OSError) as exc:
        print(f'Could not complete scraping: {exc}')
        raise SystemExit(1)


if __name__ == '__main__':
    main()
