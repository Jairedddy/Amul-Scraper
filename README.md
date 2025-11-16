# Amul Product Stock Checker Bot

<div align="center">

**An intelligent, automated web scraping solution for monitoring Amul product availability**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Selenium](https://img.shields.io/badge/Selenium-4.0+-green.svg)](https://selenium-python.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Technical Details](#technical-details)
- [Browser Support](#browser-support)
- [Troubleshooting](#troubleshooting)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

The **Amul Product Stock Checker Bot** is a sophisticated Python-based automation tool designed to monitor product availability on the official Amul e-commerce platform (shop.amul.com). This solution eliminates the need for manual, repetitive stock checks by automating the entire process through intelligent browser automation.

### What It Does

1. **Automated Browser Control**: Intelligently selects and initializes the best available browser
2. **Pincode Management**: Automatically configures delivery location
3. **Multi-Product Monitoring**: Checks multiple products in a single execution cycle
4. **Intelligent Stock Detection**: Uses multi-layered detection algorithms for accurate status reporting
5. **Comprehensive Reporting**: Provides detailed, formatted output with statistics

### Use Cases

- **Product Availability Monitoring**: Track frequently out-of-stock items (e.g., protein supplements)
- **Automated Inventory Tracking**: Monitor multiple products simultaneously
- **Time-Saving Automation**: Eliminate manual checking of multiple product pages
- **Stock Alert Preparation**: Foundation for notification systems

---

## ✨ Key Features

### 🔄 Multi-Browser Support with Intelligent Fallback

- **Automatic Browser Selection**: Tries browsers in priority order (Chrome → Brave → Edge → Firefox)
- **Seamless Fallback**: Automatically switches to next available browser if initialization fails
- **Zero Configuration**: Works out-of-the-box with automatic driver management

### 🤖 Automatic Driver Management

- **Selenium Manager Integration**: Automatically downloads and manages browser drivers
- **No Manual Setup Required**: Default configuration works without driver downloads
- **Manual Override**: Option to specify custom driver paths if needed

### 📦 Product Management

- **JSON-Based Configuration**: Easy product list management via `config.json`
- **Dynamic Product Lists**: Add or remove products without code changes
- **Structured Data**: Each product includes name and URL for clarity

### 🎯 Intelligent Stock Detection

- **Multi-Layer Detection Algorithm**:
  1. **Primary**: Detects "Sold Out" alert divs (`div.alert.alert-danger.mt-3`)
  2. **Secondary**: Validates add-to-cart button availability and state
  3. **Fallback**: Defaults to in-stock if no indicators found
- **Accurate Status Reporting**: Handles edge cases and false positives

### 📊 Comprehensive Reporting

- **Real-Time Progress**: Step-by-step progress indicators
- **Detailed Product Status**: Individual status for each product
- **Summary Statistics**: Total checked, in-stock, and out-of-stock counts
- **Formatted Output**: Professional, readable console output

### 🛡️ Robust Error Handling

- **Configuration Validation**: Validates JSON structure and required fields
- **Graceful Degradation**: Continues operation even if individual checks fail
- **Helpful Error Messages**: Clear guidance when issues occur
- **Browser Fallback**: Automatically tries alternative browsers on failure

---

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────────┐
│                    Configuration Layer                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │  config.json │  │   Pincode    │  │   Products   │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                  Browser Initialization                 │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐                 │
│  │Chrome│→ │Brave │→ │ Edge │→ │Firefox│                │
│  └──────┘  └──────┘  └──────┘  └──────┘                 │
│     │         │         │         │                     │
│     └─────────┴─────────┴─────────┘                     │
│              (Automatic Fallback)                       │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                    Web Automation                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │  Navigation  │  │  Pincode Set │  │ Stock Check  │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                   Stock Detection                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │ Alert Check  │  │ Button Check │  │   Fallback   │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                    Result Reporting                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │  Individual  │  │   Summary    │  │  Statistics  │   │
│  │    Status    │  │   Report     │  │              │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────┘
```

### Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Language** | Python | 3.11+ |
| **Automation Framework** | Selenium WebDriver | 4.0+ |
| **Driver Management** | Selenium Manager | Built-in |
| **Configuration** | JSON | Standard |
| **Browser Support** | Chrome, Brave, Edge, Firefox | Latest |

---

## 📦 Prerequisites

### System Requirements

- **Operating System**: Windows 10/11, macOS, or Linux
- **Python**: Version 3.11 or higher
- **Internet Connection**: Required for web scraping and driver downloads
- **Browser**: At least one of the following installed:
  - Google Chrome
  - Brave Browser
  - Microsoft Edge
  - Mozilla Firefox

### Python Installation

1. **Download Python**:
   - Visit [python.org/downloads](https://www.python.org/downloads/)
   - Download Python 3.11 or higher
   - **Important**: Check "Add Python to PATH" during installation

2. **Verify Installation**:
   ```bash
   python --version
   # Should display: Python 3.11.x or higher
   ```

### Browser Installation

The bot will automatically detect installed browsers. Ensure at least one is installed:

- **Chrome**: [Download Chrome](https://www.google.com/chrome/)
- **Brave**: [Download Brave](https://brave.com/download/)
- **Edge**: Pre-installed on Windows 10/11
- **Firefox**: [Download Firefox](https://www.mozilla.org/firefox/)

---

## 🔧 Installation

### Step 1: Clone or Download the Project

```bash
# Using Git
git clone <repository-url>
cd "Amul Web Scraper/Python_Bot"

# Or download and extract the ZIP file
```

### Step 2: Install Python Dependencies

```bash
# Navigate to the project directory
cd Python_Bot

# Install required packages
pip install -r requirements.txt

# Or install directly
pip install selenium>=4.0.0
```

### Step 3: Verify Installation

```bash
# Test Python import
python -c "import selenium; print(selenium.__version__)"
```

### Step 4: Configure the Application

Edit `config.json` (see [Configuration](#configuration) section for details):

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
            "url": "https://shop.amul.com/en/product/..."
        }
    ]
}
```

**Note**: Leave driver paths empty (`""`) to use automatic driver management (recommended).

---

## ⚙️ Configuration

### Configuration File Structure

The application uses `config.json` for all configuration settings. This approach provides:

- ✅ **Flexibility**: Change settings without modifying code
- ✅ **Version Control Friendly**: Easy to manage different configurations
- ✅ **User-Friendly**: Non-technical users can update settings
- ✅ **No Runtime Input**: Faster execution, no manual input required

### Configuration Schema

```json
{
    "pincode": "string",
    "browser_drivers": {
        "chrome": "string",
        "brave": "string",
        "edge": "string",
        "firefox": "string"
    },
    "products": [
        {
            "name": "string",
            "url": "string"
        }
    ]
}
```

### Configuration Parameters

| Parameter | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| `pincode` | string | Yes | 6-digit Indian postal code for delivery area | `"500085"` |
| `browser_drivers` | object | No | Manual driver paths (leave empty for auto) | See below |
| `browser_drivers.chrome` | string | No | Path to ChromeDriver executable | `"C:\\TOOLS\\chromedriver.exe"` |
| `browser_drivers.brave` | string | No | Path to ChromeDriver for Brave | `"C:\\TOOLS\\chromedriver.exe"` |
| `browser_drivers.edge` | string | No | Path to EdgeDriver executable | `"C:\\TOOLS\\msedgedriver.exe"` |
| `browser_drivers.firefox` | string | No | Path to GeckoDriver executable | `"C:\\TOOLS\\geckodriver.exe"` |
| `products` | array | Yes | List of products to monitor | See below |
| `products[].name` | string | Yes | Display name for the product | `"Amul Whey Protein"` |
| `products[].url` | string | Yes | Full URL to product page | `"https://shop.amul.com/..."` |

### Example Configuration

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
            "name": "Amul Chocolate Whey Protein (34g) - Pack of 60 Sachets",
            "url": "https://shop.amul.com/en/product/amul-chocolate-whey-protein-34-g-or-pack-of-60-sachets"
        },
        {
            "name": "Amul High Protein Plain Lassi (200ml) - Pack of 30",
            "url": "https://shop.amul.com/en/product/amul-high-protein-plain-lassi-200-ml-or-pack-of-30"
        }
    ]
}
```

### Path Format Guidelines

- **Windows**: Use double backslashes (`\\`) or forward slashes (`/`)
  - ✅ `"C:\\TOOLS\\chromedriver.exe"`
  - ✅ `"C:/TOOLS/chromedriver.exe"`
- **macOS/Linux**: Use forward slashes (`/`)
  - ✅ `"/usr/local/bin/chromedriver"`
- **Empty Paths**: Leave as empty string (`""`) for automatic driver management

---

## 🚀 Usage

### Basic Usage

1. **Ensure Configuration**: Verify `config.json` is properly configured
2. **Run the Script**:
   ```bash
   python app.py
   ```

### Expected Output

```
================================================================================
AMUL PRODUCT STOCK CHECKER
================================================================================

[STEP 1/4] Initializing browser...
✓ Browser initialized successfully: Chrome

[STEP 2/4] Navigating to Amul website...
✓ Page loaded: https://shop.amul.com/en/

[STEP 3/4] Setting delivery pincode...
✓ Pincode 500085 selected successfully

[STEP 4/4] Checking product stock...
--------------------------------------------------------------------------------

[1/5] Checking: Amul Chocolate Whey Protein (34g) - Pack of 60 Sachets
   URL: https://shop.amul.com/en/product/...
   Status: ❌ OUT OF STOCK

[2/5] Checking: Amul Chocolate Whey Protein (34g) - Pack of 30 Sachets
   Status: ✅ IN STOCK

...

================================================================================
STOCK CHECK SUMMARY
================================================================================

❌ Amul Chocolate Whey Protein (34g) - Pack of 60 Sachets
   Status: OUT OF STOCK

✅ Amul Chocolate Whey Protein (34g) - Pack of 30 Sachets
   Status: IN STOCK

--------------------------------------------------------------------------------
Total Products Checked: 5
✅ In Stock: 2
❌ Out of Stock: 3
================================================================================

✓ Browser closed. Stock check completed!
```

### Advanced Usage

#### Custom Driver Paths

If automatic driver management fails, specify manual paths in `config.json`:

```json
{
    "pincode": "500085",
    "browser_drivers": {
        "chrome": "C:\\TOOLS\\chromedriver_win64\\chromedriver.exe",
        "brave": "C:\\TOOLS\\chromedriver_win64\\chromedriver.exe",
        "edge": "C:\\TOOLS\\edgedriver_win64\\msedgedriver.exe",
        "firefox": "C:\\TOOLS\\geckodriver_win64\\geckodriver.exe"
    },
    "products": [...]
}
```

#### Multiple Product Monitoring

Add multiple products to the `products` array:

```json
{
    "products": [
        {
            "name": "Product 1",
            "url": "https://shop.amul.com/en/product/product-1"
        },
        {
            "name": "Product 2",
            "url": "https://shop.amul.com/en/product/product-2"
        }
    ]
}
```

---

## 🔍 Technical Details

### Execution Flow

1. **Configuration Loading** (`app.py` lines 22-45)
   - Loads `config.json` from project directory
   - Validates JSON structure and required fields
   - Provides default values if configuration is missing
   - Validates product list structure

2. **Browser Initialization** (`app.py` lines 56-194)
   - Attempts browsers in priority order: Chrome → Brave → Edge → Firefox
   - First tries automatic driver management (Selenium Manager)
   - Falls back to manual driver paths if configured
   - Provides helpful error messages if all browsers fail

3. **Website Navigation** (`app.py` lines 208-212)
   - Navigates to `https://shop.amul.com/en/`
   - Waits for page load completion
   - Maximizes browser window for optimal visibility

4. **Pincode Configuration** (`app.py` lines 215-252)
   - Locates pincode input field (`id="search"`)
   - Scrolls element into view for reliability
   - Clears existing value and enters configured pincode
   - Selects pincode from dropdown (Enter key or click)
   - Includes fallback mechanisms for reliability

5. **Stock Status Checking** (`app.py` lines 254-330)
   - Iterates through each product in configuration
   - Navigates to individual product pages
   - Applies multi-layer stock detection algorithm
   - Records status for each product

6. **Result Reporting** (`app.py` lines 332-350)
   - Displays formatted summary with all products
   - Calculates and displays statistics
   - Closes browser gracefully

### Stock Detection Algorithm

The bot uses a sophisticated multi-layer detection approach:

#### Layer 1: Primary Detection (Alert Div)
```python
# Checks for: div.alert.alert-danger.mt-3
# If found with "Sold Out" text → OUT OF STOCK
```

#### Layer 2: Secondary Detection (Add-to-Cart Button)
```python
# Checks for: //button[contains(..., 'cart')]
# If button is enabled → IN STOCK
# If button is disabled → OUT OF STOCK
```

#### Layer 3: Fallback
```python
# If no indicators found → IN STOCK (default assumption)
```

### Element Selectors

| Element | Selector Type | Selector | Purpose |
|---------|---------------|----------|---------|
| Pincode Input | ID | `#search` | Locate pincode input field |
| Stock Alert | CSS | `div.alert.alert-danger.mt-3` | Detect "Sold Out" status |
| Add-to-Cart Button | XPath | `//button[contains(..., 'cart')]` | Verify product availability |

### Timing and Waits

- **Page Load Wait**: 3 seconds after navigation
- **Pincode Input Wait**: 2 seconds for dropdown appearance
- **Product Check Wait**: 2 seconds per product page
- **WebDriverWait Timeout**: 15 seconds for element interactions
- **Scroll Delay**: 0.5 seconds for element visibility

---

## 🌐 Browser Support

### Supported Browsers

| Browser | Driver | Automatic Support | Manual Configuration |
|---------|--------|-------------------|----------------------|
| **Chrome** | ChromeDriver | ✅ Yes | ✅ Yes |
| **Brave** | ChromeDriver | ✅ Yes | ✅ Yes |
| **Edge** | EdgeDriver | ✅ Yes | ✅ Yes |
| **Firefox** | GeckoDriver | ✅ Yes | ✅ Yes |

### Browser Priority Order

The bot attempts to initialize browsers in this order:

1. **Chrome** (Primary)
2. **Brave** (Fallback 1)
3. **Edge** (Fallback 2)
4. **Firefox** (Fallback 3)

### Automatic Driver Management

**Default Behavior**: The bot uses Selenium Manager (built into Selenium 4.6+) to automatically:
- Detect browser version
- Download matching driver
- Manage driver lifecycle
- Update drivers as needed

**Benefits**:
- ✅ No manual driver downloads required
- ✅ Automatic version matching
- ✅ No configuration needed
- ✅ Always up-to-date drivers

### Manual Driver Setup (If Needed)

If automatic driver management fails, you can manually configure drivers:

#### ChromeDriver (Chrome & Brave)

1. **Check Chrome Version**:
   - Open Chrome → `chrome://version/`
   - Note version number

2. **Download**:
   - Visit: [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/)
   - Download matching version

3. **Configure**:
   ```json
   "chrome": "C:\\TOOLS\\chromedriver.exe",
   "brave": "C:\\TOOLS\\chromedriver.exe"
   ```

#### EdgeDriver (Edge)

1. **Check Edge Version**:
   - Open Edge → `edge://version/`
   - Note version number

2. **Download**:
   - Visit: [Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)
   - Download matching version

3. **Configure**:
   ```json
   "edge": "C:\\TOOLS\\msedgedriver.exe"
   ```

#### GeckoDriver (Firefox)

1. **Check Firefox Version**:
   - Open Firefox → `about:support`
   - Note version number

2. **Download**:
   - Visit: [GeckoDriver Releases](https://github.com/mozilla/geckodriver/releases)
   - Download latest release

3. **Configure**:
   ```json
   "firefox": "C:\\TOOLS\\geckodriver.exe"
   ```

### Quick Download Links

| Browser | Driver | Download Link |
|---------|--------|---------------|
| Chrome | ChromeDriver | [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/) |
| Brave | ChromeDriver | Same as Chrome |
| Edge | EdgeDriver | [Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/) |
| Firefox | GeckoDriver | [GeckoDriver Releases](https://github.com/mozilla/geckodriver/releases) |

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. ❌ No Browser Could Be Initialized

**Error Message**:
```
❌ ERROR: Could not initialize any browser
```

**Possible Causes**:
- No browsers installed
- Driver version mismatch
- Antivirus blocking automation
- Network issues preventing driver download

**Solutions**:
1. Install at least one supported browser
2. Check internet connection for automatic driver download
3. Add exception in antivirus for project folder
4. Manually download and configure drivers (see [Browser Support](#browser-support))

#### 2. ⚠️ Config.json Not Found

**Error Message**:
```
⚠️ Warning: config.json not found. Using default values.
```

**Solution**:
1. Create `config.json` in project root directory
2. Use the template from [Configuration](#configuration) section
3. Ensure JSON syntax is valid (use double quotes, proper commas)

#### 4. ❌ No Products Found

**Error Message**:
```
❌ Error: No products found in config.json.
```

**Solution**:
1. Add products array to `config.json`
2. Ensure each product has `name` and `url` fields
3. Validate JSON syntax

#### 5. ⚠️ Invalid JSON in Config

**Error Message**:
```
⚠️ Warning: Invalid JSON in config.json
```

**Solution**:
1. Validate JSON using [JSONLint](https://jsonlint.com/)
2. Ensure all strings use double quotes
3. Check for trailing commas
4. Verify file encoding is UTF-8

#### 6. ModuleNotFoundError: No module named 'selenium'

**Error Message**:
```
ModuleNotFoundError: No module named 'selenium'
```

**Solution**:
```bash
pip install selenium
# Or
python3 -m pip install selenium
```

#### 7. Browser Opens But Pincode Not Selected

**Symptoms**: Script continues but pincode dropdown doesn't appear

**Solutions**:
1. Verify pincode is valid (6-digit Indian postal code)
2. Check internet connection
3. Verify website structure hasn't changed
4. Increase wait times if needed (modify `time.sleep()` values)

#### 8. Stock Status Incorrect

**Symptoms**: Products show wrong stock status

**Solutions**:
1. Website structure may have changed
2. Check if selectors need updating
3. Verify product URLs are correct
4. Review browser console for errors

#### 9. Driver Version Mismatch

**Error Message**:
```
SessionNotCreatedException: ... version mismatch
```

**Solution**:
1. Update browser to latest version
2. Let automatic driver management handle it, OR
3. Download matching driver version manually

#### 10. Permission Denied Errors

**Error Message**:
```
PermissionError: [Errno 13] Permission denied
```

**Solution**:
1. Run script as administrator (Windows)
2. Check file permissions
3. Ensure driver executable has execute permissions (Linux/macOS)

---

## 📁 Project Structure

```
Amul Web Scraper/
│
├── Python_Bot/
│   ├── app.py                      # Main application script
│   ├── config.json                 # Configuration file
│   ├── requirements.txt            # Python dependencies
│   ├── README.md                   # This documentation
│   └── WEBDRIVER_SETUP_GUIDE.md    # Detailed driver setup guide
│
└── (Other project folders)
```

### File Descriptions

| File | Description | Lines |
|------|-------------|-------|
| `app.py` | Main Python script containing all bot logic, browser initialization, and stock checking | 351 |
| `config.json` | Configuration file for pincode, browser drivers, and product list | Variable |
| `requirements.txt` | Python package dependencies | 3 |
| `README.md` | Comprehensive project documentation | This file |
| `WEBDRIVER_SETUP_GUIDE.md` | Detailed guide for manual driver setup | 215 |

### Code Organization

- **Lines 1-20**: Imports and dependencies
- **Lines 22-45**: Configuration loading and validation
- **Lines 56-194**: Browser initialization with fallback logic
- **Lines 196-206**: Application header and browser setup
- **Lines 208-252**: Website navigation and pincode configuration
- **Lines 254-330**: Product stock checking loop
- **Lines 332-351**: Result reporting and cleanup

---

## 🔮 Future Enhancements

Potential improvements for future versions:

- [ ] **Email Notifications**: Send email alerts when products come back in stock
- [ ] **SMS/WhatsApp Alerts**: Mobile notifications for stock availability
- [ ] **Scheduled Execution**: Cron jobs or task scheduler integration
- [ ] **Database Storage**: Store stock history in SQLite/PostgreSQL
- [ ] **Web Dashboard**: Web interface to view stock status and history
- [ ] **REST API**: Programmatic access via API endpoints
- [ ] **File Logging**: Persistent logging for debugging and audit trails
- [ ] **Headless Mode**: Run without opening browser window
- [ ] **Parallel Processing**: Check multiple products simultaneously
- [ ] **Retry Logic**: Automatic retries for failed checks
- [ ] **Export Results**: Export results to CSV/Excel/JSON
- [ ] **Multi-Pincode Support**: Check stock for multiple delivery areas
- [ ] **Price Tracking**: Monitor price changes alongside stock
- [ ] **Telegram Bot Integration**: Real-time notifications via Telegram
- [ ] **Docker Support**: Containerized deployment

---

## 🤝 Contributing

Contributions are welcome! Areas for contribution:

- **Bug Fixes**: Report and fix issues
- **Feature Additions**: Implement new features from the roadmap
- **Documentation**: Improve documentation and examples
- **Code Optimization**: Performance improvements and refactoring
- **Testing**: Add unit tests and integration tests
- **Browser Support**: Add support for additional browsers

### Contribution Guidelines

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is provided as-is for educational and personal use.

**Important Notes**:
- **Rate Limiting**: The bot includes delays between actions to avoid overwhelming the server
- **Website Changes**: If the Amul website structure changes, selectors may need updating
- **Legal Compliance**: Ensure compliance with website terms of service
- **Browser Version**: Keep browsers and drivers updated for best compatibility

---

## 👤 Author

Created for automating Amul product stock monitoring.

---

## 🙏 Acknowledgments

- **Selenium WebDriver Team**: Excellent browser automation framework
- **Microsoft**: EdgeDriver and Edge browser
- **Google**: ChromeDriver and Chrome browser
- **Mozilla**: GeckoDriver and Firefox browser
- **Brave Software**: Brave browser
- **Amul**: Products and e-commerce platform

---

## 📞 Support

For issues, questions, or contributions:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review `WEBDRIVER_SETUP_GUIDE.md` for driver-related issues
3. Open an issue on the repository
4. Check existing issues for similar problems

---

<div align="center">

**Last Updated**: November 2024  
**Version**: 2.0.0  
**Python Version**: 3.11+  
**Selenium Version**: 4.0+

Made with ❤️ for automated stock monitoring

</div>
