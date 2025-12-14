import os
import json
import time
import logging
import asyncio
from datetime import datetime
from typing import List

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

config_path = os.path.join(os.path.dirname(__file__), "config.json")
try:
    with open(config_path, 'r') as f:
        config = json.load(f)
        pincode = config.get("pincode", "500085")
        browser_drivers = config.get("browser_drivers", {})
        products = config.get("products", [])
except FileNotFoundError:
    print("⚠️  Warning: config.json not found. Using default values.")
    pincode = "500085"
    browser_drivers = {}
    products = []
except json.JSONDecodeError:
    print("⚠️  Warning: Invalid JSON in config.json. Using default values.")
    pincode = "500085"
    browser_drivers = {}
    products = []

if not products:
    print("❌ Error: No products found in config.json.")
    print("   Please add products to the 'products' array in config.json.")
    print("   Format: [{\"name\": \"Product Name\", \"url\": \"Product URL\"}, ...]")
    exit(1)

for idx, product in enumerate(products, 1):
    if not isinstance(product, dict):
        print(f"❌ Error: Product {idx} in config.json is not a valid object.")
        exit(1)
    if "name" not in product or "url" not in product:
        print(f"❌ Error: Product {idx} in config.json is missing 'name' or 'url' field.")
        exit(1)

def initialize_browser():
    """
    Initialize browser with fallback order: Chrome -> Brave -> Edge -> Firefox
    First tries automatic driver management (Selenium Manager), then falls back to configured paths
    Returns: (driver, browser_name) tuple
    """
    browser_priority = [
        ("chrome", "Chrome"),
        ("brave", "Brave"),
        ("edge", "Edge"),
        ("firefox", "Firefox")
    ]
    
    failed_browsers = []
    
    for browser_key, browser_name in browser_priority:
        try:
            if browser_key == "chrome":
                options = ChromeOptions()
                options.add_argument("--start-maximized")
                driver = webdriver.Chrome(options=options)
                return driver, browser_name
            
            elif browser_key == "brave":
                options = ChromeOptions()
                options.add_argument("--start-maximized")
                brave_paths = [
                    r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
                    r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe",
                    os.path.expanduser(r"~\AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe")
                ]
                brave_binary = None
                for path in brave_paths:
                    if os.path.exists(path):
                        brave_binary = path
                        break
                
                if brave_binary:
                    options.binary_location = brave_binary
                    driver = webdriver.Chrome(options=options)
                    return driver, browser_name
                else:
                    failed_browsers.append(f"{browser_name} (browser not found)")
                    continue
            
            elif browser_key == "edge":
                options = EdgeOptions()
                options.add_argument("--start-maximized")
                driver = webdriver.Edge(options=options)
                return driver, browser_name
            
            elif browser_key == "firefox":
                options = FirefoxOptions()
                options.add_argument("--start-maximized")
                driver = webdriver.Firefox(options=options)
                return driver, browser_name
        
        except Exception as e:
            failed_browsers.append(f"{browser_name} (auto-driver failed: {str(e)[:50]})")
            driver_path = browser_drivers.get(browser_key, "")
            
            if driver_path and os.path.exists(driver_path):
                try:
                    if browser_key == "chrome":
                        options = ChromeOptions()
                        options.add_argument("--start-maximized")
                        driver = webdriver.Chrome(service=ChromeService(driver_path), options=options)
                        return driver, browser_name
                    
                    elif browser_key == "brave":
                        options = ChromeOptions()
                        options.add_argument("--start-maximized")
                        brave_paths = [
                            r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
                            r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe",
                            os.path.expanduser(r"~\AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe")
                        ]
                        brave_binary = None
                        for path in brave_paths:
                            if os.path.exists(path):
                                brave_binary = path
                                break
                        
                        if brave_binary:
                            options.binary_location = brave_binary
                        driver = webdriver.Chrome(service=ChromeService(driver_path), options=options)
                        return driver, browser_name
                    
                    elif browser_key == "edge":
                        options = EdgeOptions()
                        options.add_argument("--start-maximized")
                        driver = webdriver.Edge(service=EdgeService(driver_path), options=options)
                        return driver, browser_name
                    
                    elif browser_key == "firefox":
                        options = FirefoxOptions()
                        options.add_argument("--start-maximized")
                        driver = webdriver.Firefox(service=FirefoxService(driver_path), options=options)
                        return driver, browser_name
                
                except Exception as e2:
                    failed_browsers[-1] = f"{browser_name} (configured path also failed: {str(e2)[:50]})"
                    continue
            else:
                continue
    
    print("=" * 80)
    print("❌ ERROR: Could not initialize any browser")
    print("=" * 80)
    print()
    print("Failed attempts:")
    for browser_info in failed_browsers:
        print(f"  • {browser_info}")
    print()
    print("SOLUTION: Please download a browser driver manually.")
    print()
    print("Quick Download Links:")
    print("  • ChromeDriver: https://googlechromelabs.github.io/chrome-for-testing/")
    print("  • EdgeDriver:   https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/")
    print("  • GeckoDriver:  https://github.com/mozilla/geckodriver/releases")
    print()
    print("After downloading:")
    print("  1. Extract the driver executable")
    print("  2. Update the 'browser_drivers' section in config.json with the driver path")
    print("  3. Run the script again")
    print()
    print("For detailed instructions, see: WEBDRIVER_SETUP_GUIDE.md")
    print("=" * 80)
    exit(1)

print("=" * 80)
print("AMUL PRODUCT STOCK CHECKER")
print("=" * 80)
print()

print("[STEP 1/4] Initializing browser...")
driver, browser_name = initialize_browser()
wait = WebDriverWait(driver, 15)
print(f"✓ Browser initialized successfully: {browser_name}")
print()

print("[STEP 2/4] Navigating to Amul website...")
driver.get("https://shop.amul.com/en/")
time.sleep(3)
print("✓ Page loaded: https://shop.amul.com/en/")
print()

def set_pincode(driver, wait, pincode, silent=False):
    """
    Set the delivery pincode on the current page.
    Handles pincode input field that may appear on any page.
    
    Args:
        driver: Selenium WebDriver instance
        wait: WebDriverWait instance
        pincode: Pincode string to set
        silent: If True, don't print messages (for repeated calls)
    
    Returns:
        bool: True if pincode was set successfully, False otherwise
    """
    try:
        # Try to find pincode input field by ID
        pincode_input = wait.until(EC.element_to_be_clickable((By.ID, "search")))
        driver.execute_script("arguments[0].scrollIntoView(true);", pincode_input)
        time.sleep(0.5)
        
        pincode_input.click()
        time.sleep(0.5)
        
        try:
            pincode_input.clear()
        except:
            driver.execute_script("arguments[0].value = '';", pincode_input)
        
        pincode_input.send_keys(pincode)
        time.sleep(2)
        
        try:
            pincode_input.send_keys(Keys.ENTER)
            time.sleep(1)
        except:
            try:
                dropdown_item = wait.until(
                    EC.element_to_be_clickable((By.XPATH, f"//li[contains(text(), '{pincode}')]"))
                )
                dropdown_item.click()
            except:
                pass
        
        time.sleep(2)
        if not silent:
            print(f"✓ Pincode {pincode} selected successfully")
        return True
    except:
        # Pincode input field not found - might not be needed on this page
        return False

print("[STEP 3/4] Setting delivery pincode...")
set_pincode(driver, wait, pincode)
print()
print("[STEP 4/4] Checking product stock...")
print("-" * 80)
print()
results = []
in_stock_count = 0
out_of_stock_count = 0

for idx, product in enumerate(products, 1):
    product_name = product["name"]
    product_url = product["url"]
    
    print(f"[{idx}/{len(products)}] Checking: {product_name}")
    print(f"   URL: {product_url}")
    
    driver.get(product_url)
    time.sleep(2)
    
    # Check if pincode input is prompted again on product page
    try:
        pincode_input_check = driver.find_elements(By.ID, "search")
        if pincode_input_check:
            # Wait a bit to see if it becomes visible/clickable
            time.sleep(1)
            try:
                pincode_input_check = wait.until(EC.presence_of_element_located((By.ID, "search")))
                if pincode_input_check.is_displayed():
                    print(f"   ⚠️  Pincode prompt detected, setting pincode...")
                    set_pincode(driver, wait, pincode, silent=True)
                    print(f"   ✓ Pincode set successfully")
                    time.sleep(2)  # Wait for page to update after pincode
            except:
                pass
    except:
        pass
    
    status = "UNKNOWN STATUS"
    status_symbol = "⚠️"
    
    try:
        sold_out_alert = driver.find_element(By.CSS_SELECTOR, "div.alert.alert-danger.mt-3")
        alert_text = sold_out_alert.text.strip().lower()
        
        if "sold out" in alert_text:
            status = "OUT OF STOCK"
            status_symbol = "❌"
            out_of_stock_count += 1
        else:
            status = "IN STOCK"
            status_symbol = "✅"
            in_stock_count += 1
    except:
        try:
            add_to_cart_buttons = driver.find_elements(By.XPATH, "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add to cart') or contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'cart')]")
            
            if add_to_cart_buttons:
                for btn in add_to_cart_buttons:
                    if btn.is_enabled():
                        status = "IN STOCK"
                        status_symbol = "✅"
                        in_stock_count += 1
                        break
                else:
                    status = "OUT OF STOCK"
                    status_symbol = "❌"
                    out_of_stock_count += 1
            else:
                status = "IN STOCK"
                status_symbol = "✅"
                in_stock_count += 1
        except:
            status = "IN STOCK"
            status_symbol = "✅"
            in_stock_count += 1
    
    results.append({
        "name": product_name,
        "status": status,
        "symbol": status_symbol
    })
    
    print(f"   Status: {status_symbol} {status}")
    print()
print("=" * 80)
print("STOCK CHECK SUMMARY")
print("=" * 80)
print()

for result in results:
    print(f"{result['symbol']} {result['name']}")
    print(f"   Status: {result['status']}")
    print()

print("-" * 80)
print(f"Total Products Checked: {len(products)}")
print(f"✅ In Stock: {in_stock_count}")
print(f"❌ Out of Stock: {out_of_stock_count}")
print(f"⚠️  Unknown Status: {len(products) - in_stock_count - out_of_stock_count}")
print("-" * 80)
print()

# Group products by status
in_stock_products = [r['name'] for r in results if r['status'] == "IN STOCK"]
out_of_stock_products = [r['name'] for r in results if r['status'] == "OUT OF STOCK"]
unknown_status_products = [r['name'] for r in results if r['status'] == "UNKNOWN STATUS"]

# Display detailed lists
if in_stock_products:
    print("✅ PRODUCTS IN STOCK:")
    for idx, product_name in enumerate(in_stock_products, 1):
        print(f"   {idx}. {product_name}")
    print()

if out_of_stock_products:
    print("❌ PRODUCTS OUT OF STOCK:")
    for idx, product_name in enumerate(out_of_stock_products, 1):
        print(f"   {idx}. {product_name}")
    print()

if unknown_status_products:
    print("⚠️  PRODUCTS WITH UNKNOWN STATUS:")
    for idx, product_name in enumerate(unknown_status_products, 1):
        print(f"   {idx}. {product_name}")
    print()

print("=" * 80)

driver.quit()
print("\n✓ Browser closed. Stock check completed!")