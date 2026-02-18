import time
import requests
import os
from collections import Counter
import re
from deep_translator import GoogleTranslator
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

USERNAME = "YOUR_USERNAME"
ACCESS_KEY = "YOUR_ACCESS_KEY"

BROWSERSTACK_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

options = Options()

options.set_capability("browserName", "Chrome")
options.set_capability("browserVersion", "latest")
options.set_capability("bstack:options", {
    "os": "Windows",
    "osVersion": "11",
    "projectName": "El Pais Project",
    "buildName": "El Pais Scraper Build",
    "sessionName": "Opinion Scraper Test"
})

driver = webdriver.Remote(
    command_executor=BROWSERSTACK_URL,
    options=options
)
try:
    # scrapping part
    driver.get("https://elpais.com/opinion/")
    driver.maximize_window()
    time.sleep(5)

    articles = driver.find_elements(By.CSS_SELECTOR, "article h2 a")
    top_5 = articles[:5]

    links = []

    for article in top_5:
        link = article.get_attribute("href")
        links.append(link)

    spanish_titles = []

    # Create images folder once (outside loop ideally)
    if not os.path.exists("images"):
        os.makedirs("images")

    for link in links:
        driver.get(link)
        time.sleep(3)

        # Get Title
        title = driver.find_element(By.TAG_NAME, "h1").text
        print("Spanish Title:", title)
        spanish_titles.append(title)

        try:
            image = driver.find_element(By.CSS_SELECTOR, "article img")
            image_url = image.get_attribute("src")

            img_data = requests.get(image_url).content
            file_name = f"images/{title[:20].replace(' ', '_')}.jpg"

            with open(file_name, "wb") as f:
                f.write(img_data)

            print("Image saved:", file_name)

        except Exception:

            print("No image found for this article")

        # Get Content
        paragraphs = driver.find_elements(By.TAG_NAME, "p")
        content = "\n".join([p.text for p in paragraphs])

        print("Content:")
        print(content)
        print("=" * 80)

    # translation part

    translated_titles = []

    print("\nTranslated Titles:\n")

    for title in spanish_titles:
        translated = GoogleTranslator(source='es', target='en').translate(title)
        print("English Title:", translated)
        translated_titles.append(translated)

        # word frequency part

        all_words = []

        for eng_title in translated_titles:
            # Remove punctuation
            clean_title = re.sub(r'[^\w\s]', '', eng_title)

            words = clean_title.lower().split()
            all_words.extend(words)

        word_count = Counter(all_words)

        print("\nRepeated Words (more than 2 times):\n")
        found = False
        for word, count in word_count.items():
            if count > 2:
                print(word, ":", count)
        if not found:
            print("No Words Repeated More Than 2 Times")

except Exception as e:
    print("something went wrong",e)

finally:
    driver.quit()







