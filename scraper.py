from seleniumbase import SB
import json

def scrape_ministry_news():
    url = "https://mindev.gov.ua/timeline?&type=posts"
    
    # uc=True enables Undetected Mode
    # test=True provides extra helper methods
    with SB(uc=True, test=True) as sb:
        print(f"Navigating to {url}...")
        sb.uc_open_with_reconnect(url, reconnect_time=4)
        
        # If Cloudflare presents a "Verify you are human" checkbox, 
        # SeleniumBase will attempt to click it automatically.
        sb.uc_gui_click_captcha() 

        # Wait for the specific container to be visible
        sb.wait_for_element("div.news-item", timeout=15)
        
        # Extract the data
        news_items = []
        # Find all news cards
        cards = sb.find_elements("div.news-item")
        
        for card in cards:
            try:
                # Using CSS selectors for cleaner extraction
                title_el = card.find_element("css selector", "a.news-item_title")
                date_el = card.find_element("css selector", "p.news-item_info-date-time")
                content_el = card.find_element("css selector", "p.news-item_subtitle")
                
                news_items.append({
                    "date": date_el.text.strip(),
                    "title": title_el.text.strip(),
                    "content": content_el.text.strip(),
                    "link": title_el.get_attribute("href")
                })
            except Exception:
                continue

        # Output to console
        print(f"\n--- Scraped {len(news_items)} Articles ---")
        for item in news_items:
            print(f"Date: {item['date']}")
            print(f"Title: {item['title']}")
            print("-" * 20)

        # Save results to JSON
        with open('ministry_news.json', 'w', encoding='utf-8') as f:
            json.dump(news_items, f, ensure_ascii=False, indent=4)
            print("\nData saved to ministry_news.json")

if __name__ == "__main__":
    scrape_ministry_news()
