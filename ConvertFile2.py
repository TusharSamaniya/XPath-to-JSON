from selenium import webdriver
from selenium.webdriver.common.by import By
import json
import time

driver = webdriver.Chrome()

url = "https://en.wikipedia.org/wiki/List_of_FIFA_World_Cup_finals"
driver.get(url)

time.sleep(2)

data = []

for i in range(1, 11):

    year_xpath = f'//*[@id="mw-content-text"]/div[2]/table[4]/tbody/tr[{i}]/th'
    winner_xpath = f'//*[@id="mw-content-text"]/div[2]/table[4]/tbody/tr[{i}]/td[1]'
    score_xpath = f'//*[@id="mw-content-text"]/div[2]/table[4]/tbody/tr[{i}]/td[2]'
    runner_xpath = f'//*[@id="mw-content-text"]/div[2]/table[4]/tbody/tr[{i}]/td[3]'

    row_data = {
        "year": driver.find_element(By.XPATH, year_xpath).text,
        "winner": driver.find_element(By.XPATH, winner_xpath).text,
        "score": driver.find_element(By.XPATH, score_xpath).text,
        "runner_up": driver.find_element(By.XPATH, runner_xpath).text
    }

    data.append(row_data)

driver.quit()

# Convert to JSON format
json_data = json.dumps(data, indent=4, ensure_ascii=False)

print(json_data)