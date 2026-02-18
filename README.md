l País Opinion Scraper (Selenium + Python)

## 📌 Project Overview

This project automates the extraction of articles from the Opinion section of El País using Selenium with Python.

The script performs the following tasks:

- Navigates to the Opinion section of El País
- Extracts the first 5 articles
- Prints article titles and content in Spanish
- Downloads cover images (if available)
- Translates article titles to English
- Identifies words repeated more than twice across translated titles
- Supports local execution and BrowserStack cross-browser execution

---
## ⚙️ Workflow

1. Open El País Opinion section
2. Extract first 5 article links
3. Visit each article
4. Extract Spanish title and content
5. Download article cover image (if available)
6. Translate titles to English
7. Perform word frequency analysis
8. Print repeated words (if any)

## 🛠 Technologies Used

- Python
- Selenium WebDriver
- Chrome WebDriver
- Requests (for image download)
- deep-translator (for translation)
- BrowserStack (for cross-browser testing)

---

## 📂 Project Structure
├── el_pais_scraper.py
├── README.md
├── requirements.txt
└── images/

---

## 🌐 BrowserStack Execution

To execute on BrowserStack:

1. Create a BrowserStack account.
2. Add your `USERNAME` and `ACCESS_KEY` inside the script.
3. Run the BrowserStack configuration section.
4. The script runs across multiple browsers in parallel.

---

## 📊 Features Implemented

✔ Web scraping using Selenium  
✔ Image downloading using requests  
✔ Translation API integration  
✔ Text processing and word frequency analysis  
✔ Cross-browser testing  
✔ Parallel execution  

---

## ⚠ Notes

- If no words are repeated more than twice, the script prints:
  > "No words repeated more than 2 times."
- Images are stored inside the `images` folder.

---
## 📌 Key Learning Outcomes

- Practical Selenium automation
- Handling dynamic web content
- Working with external APIs
- Text preprocessing & frequency analysis
- Cross-browser testing using BrowserStack

## 👨‍💻 Author

Saurabh Singh 