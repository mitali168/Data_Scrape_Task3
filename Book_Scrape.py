from playwright.sync_api import sync_playwright
import pandas as pd
from Get_book import getBookData
if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://books.toscrape.com/")
        # Get all the book titles on the page
        books = page.query_selector_all("article.product_pod")
        getBookData(books)
        
        # Loop through pages
        while True:
            # Check if next button exists
            next_button = page.query_selector("li.next a")
            if not next_button:
                break
            
            # Click next button
            next_button.click()
            page.wait_for_load_state("networkidle")
            
            # Get books on next page
            books = page.query_selector_all("article.product_pod")
            getBookData(books)
        browser.close()
