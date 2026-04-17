import asyncio
import json
import re
from playwright.async_api import async_playwright

STORE_URL = "https://www.njuskalo.hr/trgovina/Phone_Fix_Vukovar"

async def scrape_phonefix_store():
    products = []
    seen_links = set()
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={"width": 1920, "height": 1080},
            locale="hr-HR",
        )
        page = await context.new_page()
        
        print(f"Loading store: {STORE_URL}")
        await page.goto(STORE_URL, timeout=60000)
        
        # Accept cookies
        try:
            await page.wait_for_selector('#didomi-notice-agree-button', timeout=5000)
            await page.click('#didomi-notice-agree-button')
            print("Accepted cookies")
        except:
            pass
        
        await page.wait_for_load_state('domcontentloaded')
        await page.wait_for_timeout(3000)
        
        # Scroll to load all products
        for _ in range(5):
            await page.evaluate('window.scrollBy(0, 800)')
            await page.wait_for_timeout(800)
        
        links = await page.query_selector_all('a[href*="-oglas-"]')
        print(f"Found {len(links)} oglas links")
        
        for link in links:
            try:
                href = await link.get_attribute('href')
                
                if not href or '/predaja-oglasa' in href or 'kontakt' in href:
                    continue
                
                full_url = href if href.startswith('http') else f"https://www.njuskalo.hr{href}"
                
                if full_url in seen_links:
                    continue
                seen_links.add(full_url)
                
                text = await link.inner_text()
                name = text.strip()
                
                if len(name) < 5:
                    continue
                
                emoji = get_emoji_for_product(name)
                
                product = {
                    "name": name,
                    "specs": "",
                    "price": 0,
                    "location": "Vukovar",
                    "emoji": emoji,
                    "image": "",
                    "link": full_url
                }
                
                products.append(product)
                print(f"  - {name[:50]}")
                    
            except Exception as e:
                continue
        
        await browser.close()
    
    return products

def get_emoji_for_product(name):
    name_lower = name.lower()
    if any(x in name_lower for x in ['iphone', 'apple']):
        return "📱"
    elif any(x in name_lower for x in ['samsung', 'galaxy']):
        return "📱"
    elif any(x in name_lower for x in ['xiaomi', 'redmi', 'honor', 'huawei', 'poco']):
        return "📱"
    elif any(x in name_lower for x in ['laptop', 'hp', 'dell', 'lenovo', 'thinkpad', 'macbook']):
        return "💻"
    elif any(x in name_lower for x in ['tablet', 'ipad', 'tab s']):
        return "📱"
    elif any(x in name_lower for x in ['playstation', 'ps5', 'ps4', 'dualsense', 'controller', 'xbox', 'nintendo', 'switch']):
        return "🎮"
    elif any(x in name_lower for x in ['watch', 'smartwatch']):
        return "⌚"
    elif any(x in name_lower for x in ['romobil', 'scooter', 'električni']):
        return "🛴"
    elif any(x in name_lower for x in ['airpods', 'headphones', 'slušalice']):
        return "🎧"
    else:
        return "📦"

async def main():
    print("=" * 50)
    print("Phone Fix Vukovar - Njuskalo Scraper")
    print("=" * 50)
    
    products = await scrape_phonefix_store()
    
    if products:
        print(f"\nFound {len(products)} products!")
        
        # Generate products.js
        with open('products.js', 'w', encoding='utf-8') as f:
            f.write("// Auto-generated from Njuskalo\n")
            f.write(f"// Updated: " + __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M") + "\n\n")
            f.write("const products = [\n")
            for p in products:
                f.write("    {\n")
                f.write(f'        name: "{p["name"]}",\n')
                f.write(f'        specs: "{p["specs"]}",\n')
                f.write(f'        price: {p["price"]},\n')
                f.write(f'        location: "{p["location"]}",\n')
                f.write(f'        emoji: "{p["emoji"]}",\n')
                f.write(f'        image: "{p["image"]}",\n')
                f.write(f'        link: "{p["link"]}"\n')
                f.write("    },\n")
            f.write("];\n")
        
        print(f"Updated products.js with {len(products)} products")
        
    else:
        print("\nNo products found!")

if __name__ == "__main__":
    asyncio.run(main())
