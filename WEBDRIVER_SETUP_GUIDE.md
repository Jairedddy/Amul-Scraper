# Web Driver Setup Guide

This guide will help you download and configure web drivers for Chrome, Brave, Edge, and Firefox browsers.

## ⚡ Automatic Driver Management (Default)

**Good News!** The script now uses **Selenium Manager** which automatically downloads and manages browser drivers. **You don't need to download drivers manually** unless automatic driver management fails.

The script will:
1. **First try**: Automatic driver management (no configuration needed)
2. **If that fails**: Use manually configured driver paths from `config.json`
3. **If all fail**: Display helpful error messages with download instructions

## Browser Priority Order

The script will try to initialize browsers in this order:
1. **Chrome** (Default)
2. **Brave** (Fallback if Chrome not available)
3. **Edge** (Fallback if Brave not available)
4. **Firefox** (Fallback if Edge not available)

---

## 📥 Manual Driver Setup (Only if Automatic Fails)

If automatic driver management fails, follow the steps below to manually download and configure drivers:

---

## 1. ChromeDriver (for Chrome & Brave)

### Download Steps:

1. **Check your Chrome version:**
   - Open Chrome browser
   - Go to `chrome://version/` or `chrome://settings/help`
   - Note the version number (e.g., "131.0.6778.85")

2. **Download ChromeDriver:**
   - Visit: https://googlechromelabs.github.io/chrome-for-testing/
   - Or direct link: https://chromedriver.chromium.org/downloads
   - Download the version that matches your Chrome version
   - Select your operating system (Windows 64-bit)
   - Download the ZIP file

3. **Extract and Setup:**
   - Extract the ZIP file
   - Find `chromedriver.exe` inside
   - Copy it to a permanent location (e.g., `C:\TOOLS\chromedriver_win64\`)
   - Update the path in `config.json`:
     ```json
     "chrome": "C:\\TOOLS\\chromedriver_win64\\chromedriver.exe",
     "brave": "C:\\TOOLS\\chromedriver_win64\\chromedriver.exe"
     ```

**Note:** Brave uses the same ChromeDriver as Chrome, so you only need to download it once.

---

## 2. EdgeDriver (for Microsoft Edge)

### Download Steps:

1. **Check your Edge version:**
   - Open Edge browser
   - Go to `edge://version/` or `edge://settings/help`
   - Note the version number

2. **Download EdgeDriver:**
   - Visit: https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/
   - Select the version that matches your Edge browser version
   - Download the Windows 64-bit version
   - Extract the ZIP file

3. **Extract and Setup:**
   - Extract the ZIP file
   - Find `msedgedriver.exe` inside
   - Copy it to a permanent location (e.g., `C:\TOOLS\edgedriver_win64\`)
   - Update the path in `config.json`:
     ```json
     "edge": "C:\\TOOLS\\edgedriver_win64\\msedgedriver.exe"
     ```

**Alternative:** EdgeDriver can also be downloaded from:
- https://msedgedriver.azureedge.net/ (direct download links)

---

## 3. GeckoDriver (for Firefox)

### Download Steps:

1. **Check your Firefox version:**
   - Open Firefox browser
   - Go to `about:support` or click Help → About Firefox
   - Note the version number

2. **Download GeckoDriver:**
   - Visit: https://github.com/mozilla/geckodriver/releases
   - Download the latest release for Windows (geckodriver-vX.X.X-win64.zip)
   - Extract the ZIP file

3. **Extract and Setup:**
   - Extract the ZIP file
   - Find `geckodriver.exe` inside
   - Copy it to a permanent location (e.g., `C:\TOOLS\geckodriver_win64\`)
   - Update the path in `config.json`:
     ```json
     "firefox": "C:\\TOOLS\\geckodriver_win64\\geckodriver.exe"
     ```

---

## Quick Download Links Summary

| Browser | Driver Name | Download Link |
|---------|-------------|---------------|
| Chrome | ChromeDriver | https://googlechromelabs.github.io/chrome-for-testing/ |
| Brave | ChromeDriver (same as Chrome) | Same as Chrome |
| Edge | EdgeDriver | https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/ |
| Firefox | GeckoDriver | https://github.com/mozilla/geckodriver/releases |

---

## Configuration Example

**Default Configuration (Automatic Drivers):**
```json
{
    "pincode": "500085",
    "browser_drivers": {
        "chrome": "",
        "brave": "",
        "edge": "",
        "firefox": ""
    },
    "products": [
        {
            "name": "Product Name",
            "url": "Product URL"
        }
    ]
}
```

**Manual Configuration (If Automatic Fails):**
After downloading drivers manually, update `config.json` with the driver paths:

```json
{
    "pincode": "500085",
    "browser_drivers": {
        "chrome": "C:\\TOOLS\\chromedriver_win64\\chromedriver.exe",
        "brave": "C:\\TOOLS\\chromedriver_win64\\chromedriver.exe",
        "edge": "C:\\TOOLS\\edgedriver_win64\\msedgedriver.exe",
        "firefox": "C:\\TOOLS\\geckodriver_win64\\geckodriver.exe"
    },
    "products": [
        {
            "name": "Product Name",
            "url": "Product URL"
        }
    ]
}
```

**Note:** Leave driver paths as empty strings (`""`) to use automatic driver management. Only fill them in if automatic management fails.

---

## Important Notes

1. **Automatic First:** The script tries automatic driver management first. Only configure manual paths if automatic management fails.

2. **Version Matching:** If using manual drivers, ensure the driver version matches your browser version. Mismatched versions may cause errors.

3. **Path Format:** Use double backslashes (`\\`) in JSON paths for Windows, or forward slashes (`/`) which work on both Windows and Linux.

4. **Driver Updates:** With automatic management, drivers update automatically. For manual drivers, update them when you update your browser.

5. **Minimum Requirements:** You only need to download drivers for browsers you want to use. The script will automatically fallback to the next available browser.

6. **Brave Browser:** If you're using Brave, make sure the browser is installed. The script will automatically detect Brave's installation path.

7. **Empty Paths:** Leave driver paths empty (`""`) in `config.json` to use automatic driver management. This is the recommended approach.

---

## Troubleshooting

### "Driver not found" error:
- Check that the path in `config.json` is correct
- Ensure the driver file exists at that location
- Verify the path uses proper escaping (`\\` for Windows)

### "Version mismatch" error:
- Download a driver version that matches your browser version
- Check browser version using the methods mentioned above

### "Browser initialization failed":
- Ensure the browser is installed on your system
- Try running the script as administrator
- Check if antivirus is blocking the driver

---

## Automated Driver Management (Optional)

For easier driver management, you can use tools like:
- **webdriver-manager** (Python package): Automatically downloads and manages drivers
- **Selenium Manager**: Built into Selenium 4.6+ (may not work for all browsers)

However, manual installation gives you more control and is recommended for production use.

