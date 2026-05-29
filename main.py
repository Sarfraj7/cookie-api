from fastapi import FastAPI
from playwright.async_api import async_playwright
import asyncio

app = FastAPI()

@app.get("/get-cookie")
async def fetch_fresh_cookie():
    try:
        async with async_playwright() as p:
            # Headless mode me browser open karna
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
            )
            page = await context.new_page()
            
            # Turtlemint login page par jana
            await page.goto("https://pro.turtlemintinsurance.com/")
            
            # ==========================================
            # YAHAN LOGIN KA LOGIC AAYEGA
            # ==========================================
            # Wait for login page to load
            await page.wait_for_timeout(3000)
            
            # Example (Agar password wala system hai):
            # await page.fill('input[type="text"]', 'Aapka_Number')
            # await page.fill('input[type="password"]', 'Aapka_Password')
            # await page.click('button[type="submit"]')
            # await page.wait_for_load_state('networkidle')
            
            # Nayi cookies nikalna
            cookies = await context.cookies()
            cookie_string = "; ".join([f"{c['name']}={c['value']}" for c in cookies])
            
            await browser.close()
            
            return {
                "status": "success",
                "cookie": cookie_string
            }
            
    except Exception as e:
        return {"status": "error", "message": str(e)}

# Render ke liye server chalu rakhne ka dummy route
@app.get("/")
def home():
    return {"message": "Cookie Generator is Running!"}
