import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
from storage import save_to_json, save_to_csv


def get_page(url):
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers, timeout=5)

     
        if response.status_code == 404:
            print(f"Error: Page not found (404) — {url}")
            return None
        elif response.status_code == 403:
            print("Error: Access forbidden (403) — the site may be blocking scrapers.")
            return None
        elif response.status_code != 200:
            print(f"Error: Received status code {response.status_code}")
            return None

        return response.text

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
        return None
    except requests.exceptions.Timeout:
        print("Error: Request timed out after 5 seconds.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page: {e}")
        return None


def parse_quotes(html):
    soup = BeautifulSoup(html, 'html.parser')
    quote_divs = soup.find_all('div', class_='quote')
    quotes_data = []

    for container in quote_divs:
        text_el = container.find('span', class_='text')
        auth_el = container.find('small', class_='author')

        text   = text_el.get_text(strip=True) if text_el else "No text found"
        author = auth_el.get_text(strip=True) if auth_el else "Unknown Author"
        tags   = [tag.get_text(strip=True) for tag in container.find_all('a', class_='tag')]

        quotes_data.append({"text": text, "author": author, "tags": tags})

    return quotes_data


def get_next_page_url(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    next_button = soup.find("li", class_="next")
    if not next_button:
        return None

    link = next_button.find("a")

  
    if not link:
        return None

    href = link.get("href")
    return urljoin(base_url, href)


def scrape_all_pages(base_url):
    all_quotes = []
    current_url = base_url
    page_num = 1

    while current_url is not None:
        print(f"Scraping page {page_num}... ({current_url})")
        html = get_page(current_url)

        if html is None:
            print("Warning: Stopping early — page failed to load.")
            break

        quotes = parse_quotes(html)

        if not quotes:
            print("Warning: No quotes found on this page. Stopping.")
            break

        all_quotes.extend(quotes)
        current_url = get_next_page_url(html, base_url)
        page_num += 1
        time.sleep(1)

    return all_quotes


def filter_by_tag(quotes, tag):
    tag = tag.lower()
    return [q for q in quotes if tag in [t.lower() for t in q['tags']]]



def filter_by_author(quotes, author):
    author = author.lower()
    return [q for q in quotes if author in q['author'].lower()]


def main():
    base_url = "https://quotes.toscrape.com/"

    all_quotes = scrape_all_pages(base_url)

    if not all_quotes:
        print("Error: No data was retrieved. Check your internet connection.")
        return

    print(f"\nSuccessfully scraped {len(all_quotes)} quotes!")

    # Filtering
    print("\nFilter options:")
    print("1) Filter by tag")
    print("2) Filter by author")
    print("3) No filter — keep all quotes")
    filter_choice = input("Choice: ").strip()

    display_quotes = all_quotes

    if filter_choice == "1":
        user_tag = input("Enter tag: ").strip().lower()
        if user_tag:
            filtered = filter_by_tag(all_quotes, user_tag)
            if not filtered:
                print(f"No quotes found for tag '{user_tag}'. Keeping all quotes.")
            else:
                print(f"Found {len(filtered)} quotes with tag '{user_tag}'.")
                display_quotes = filtered

    elif filter_choice == "2":
        user_author = input("Enter author name: ").strip()
        if user_author:
            filtered = filter_by_author(all_quotes, user_author)
            if not filtered:
                print(f"No quotes found for author '{user_author}'. Keeping all quotes.")
            else:
                print(f"Found {len(filtered)} quotes by '{user_author}'.")
                display_quotes = filtered

    # Saving
    print("\nHow would you like to save the data?")
    print("1) JSON")
    print("2) CSV")
    print("3) Both")
    save_option = input("Choice: ").strip()

    if save_option == "1":
        save_to_json(display_quotes, "quotes.json")
        print("Saved to output/quotes.json")
    elif save_option == "2":
        save_to_csv(display_quotes, "quotes.csv")
        print("Saved to output/quotes.csv")
    elif save_option == "3":
        save_to_json(display_quotes, "quotes.json")
        save_to_csv(display_quotes, "quotes.csv")
        print("Saved to output/quotes.json and output/quotes.csv")
    else:
        print("Invalid choice. Data was not saved.")


if __name__ == "__main__":
    main()