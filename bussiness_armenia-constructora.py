import pandas as pd
import numpy as np
from playwright.sync_api import sync_playwright
import sqlite3
#Scraping data from Google Maps
url = "https://www.google.com/maps/search/constructoras/@4.541271,-75.6679862,14z/data=!3m1!4b1?entry=ttu&g_ep=EgoyMDI2MTIxNi4wIKXMDSoASAFQAw%3D%3D"
constructoras = []
with sync_playwright() as p: #This run a chrome browser on url for scroll and load all data to recopilate
    browser = p.chromium.launch(headless= False, channel="chrome")
    page = browser.new_page(locale = "es-CO")
    page.goto(url, wait_until="domcontentloaded")
    page.wait_for_selector('div[role="feed"]', timeout=20000)
    feed = page.locator('div[role="feed"]')
    for _ in range(5):
        feed.evaluate("el => el.scrollBy(0, 2500)")
        page.wait_for_timeout(1500)
    targets = page.locator("a.hfpxzc")
    total = targets.count()
    print("Total found: ", total)
    for i in range(total):
        try:
            target = targets.nth(i)
            name = target.get_attribute("aria-label")
            url_past = page.url
            target.scroll_into_view_if_needed()
            target.click()
            page.wait_for_function(
            "(prev) => window.location.href !== prev",
            arg=url_past,
            timeout=15000
            )
            page.wait_for_timeout(4000)
            rating_loc = page.locator('div.F7nice span[aria-hidden="true"]').first
            rating = (
                rating_loc.inner_text() if rating_loc.count() > 0 else None)
            review_loc = page.locator('div.F7nice span[aria-label*="reseña"], div.F7nice span[aria-label*="opinión"]').first
            review = (
                review_loc.get_attribute("aria-label") if review_loc.count() > 0 else None
            )
            dir_loc = page.locator('button[data-item-id="address"]')
            dir = (
                dir_loc.get_attribute("aria-label").replace("Direction: ", "")
                if dir_loc.count() > 0 else None
            )
            phone_loc = page.locator('button[data-item-id^="phone:tel:"]')
            phone = (
                phone_loc.get_attribute("aria-label").replace("Phone: ", "")
                if phone_loc.count() > 0 else None
            ) 
            web_loc = page.locator('a[data-item-id="authority"]')
            web = (
                web_loc.get_attribute("href")
                if web_loc.count() > 0 else None
            )

            constructoras.append({
                "Constructora": name,
                "Rating": rating,
                "Reviews": review,
                "Direccion":dir,
                "Telefono":phone,
                "Web": web
            })
            print(f"[{i+1}/{total}] Extraída: {name}")
        except Exception as e:
            print(f"Error en el registro {i+1}: {e}")
    browser.close()
df = pd.DataFrame(constructoras)
df = df.replace("NULL", np.nan)
cols = ["Rating", "Reviews", "Direccion", "Telefono", "Web"]
df = df.dropna(subset=cols,how="all")
df = df.drop_duplicates(subset=['Constructora'], keep='first').reset_index(drop=True)
df = df.sort_values(
    by=["Rating", "Reviews"],
    ascending=[False, False],
    na_position="last" 
).reset_index(drop=True)
df["Reviews"] = df["Reviews"].replace(np.nan, 0)
conn = sqlite3.connect("Constructoras.db")
df.to_sql("Contructoras", conn, if_exists="replace", index=False)
conn.close()
df.to_csv("constructoras_armenia_raw.csv", index=False, encoding="utf-8-sig")

