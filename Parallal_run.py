import time
import requests
import os
from collections import Counter
import re
from deep_translator import GoogleTranslator
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from concurrent.futures import ThreadPoolExecutor

# =============================
# BrowserStack Credentials
# =============================

USERNAME = "YOUR_USERNAME"
ACCESS_KEY ="YOUR_ACCESS_KEY"

BROWSERSTACK_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"


# =============================
# Test Function (One Thread)
# =============================

def run_test(thread_name):

    print(f"Starting {thread_name}")

    options = Options()

    options.set_capability("browserName", "Chrome")
    options.set_capability("browserVersion", "latest")
    options.set_capability("bstack:options", {
        "os": "Windows",
        "osVersion": "11",
        "projectName": "El Pais Project",
        "buildName": "Parallel Build",
        "sessionName": thread_name
    })

    driver = webdriver.Remote(
        command_executor=BROWSERSTACK_URL,
        options=options
    )

    try:
        # Scraping part
        driver.get("https://elpais.com/opinion/")
        driver.maximize_window()
        time.sleep(5)

        articles = driver.find_elements(By.CSS_SELECTOR, "article h2 a")
        top_5 = articles[:5]

        links = [article.get_attribute("href") for article in top_5]

        spanish_titles = []

        if not os.path.exists("images"):
            os.makedirs("images")

        for link in links:
            driver.get(link)
            time.sleep(3)

            title = driver.find_element(By.TAG_NAME, "h1").text
            print(f"{thread_name} Spanish Title:", title)
            spanish_titles.append(title)

            try:
                image = driver.find_element(By.CSS_SELECTOR, "article img")
                image_url = image.get_attribute("src")

                img_data = requests.get(image_url).content
                file_name = f"images/{thread_name}_{title[:20].replace(' ', '_')}.jpg"

                with open(file_name, "wb") as f:
                    f.write(img_data)

            except:
                pass

        # Translation
        translated_titles = []
        for title in spanish_titles:
            translated = GoogleTranslator(source='es', target='en').translate(title)
            translated_titles.append(translated)

        # Word Frequency
        all_words = []

        for eng_title in translated_titles:
            clean_title = re.sub(r'[^\w\s]', '', eng_title)
            words = clean_title.lower().split()
            all_words.extend(words)

        word_count = Counter(all_words)

        found = False
        for word, count in word_count.items():
            if count > 2:
                print(f"{thread_name} Repeated Word:", word, count)
                found = True

        if not found:
            print(f"{thread_name}: No Words Repeated More Than 2 Times")

    except Exception as e:
        print(f"{thread_name} Error:", e)

    finally:
        driver.quit()
        print(f"Finished {thread_name}")


# =============================
# Run 5 Parallel Threads
# =============================

if __name__ == "__main__":

    with ThreadPoolExecutor(max_workers=5) as executor:
        for i in range(5):
            executor.submit(run_test, f"Thread-{i+1}")
