import subprocess
import time
import json
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

# & "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\ChromeProfile"
def open_browser():
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    user_data_dir = r"C:\ChromeProfile"
    subprocess.Popen([
        chrome_path,
        "--remote-debugging-port=9222",
        f"--user-data-dir={user_data_dir}"
    ])

def connect_browser(url):
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(url)
    return driver

def login(driver,user,password):
    login_btn = driver.find_element(By.CLASS_NAME, "btn-signin.item.d-none.d-lg-inline-block")
    login_btn.click()
    time.sleep(2)
    user_box = driver.find_element(By.NAME, "username")
    user_box.clear()
    user_box.send_keys(user)
    pass_box = driver.find_element(By.NAME, "password")
    pass_box.clear()
    pass_box.send_keys(password)
    time.sleep(5)
    login_btn = driver.find_element(By.CLASS_NAME, "btn-red.btn-signin")
    login_btn.click()

def get_event(driver):
    result = []
    events = driver.find_elements(By.CSS_SELECTOR, ".row.justify-content-center")
    
    for event in events:
        box_txt = event.find_element(By.CLASS_NAME, "title")
        box_txt = box_txt.text
        box_img = event.find_element(By.CLASS_NAME, "box-img")
        img_tag = box_img.find_element(By.TAG_NAME, "img")
        img_url = img_tag.get_attribute("src")
        ticket = event.find_element(By.CLASS_NAME, "ticket-status.inline.available")
        ticket = ticket.text

    
    result.append({
        "box_txt": box_txt,
        "img_url": img_url,
        "ticket": ticket
    })
    return json.dumps(result, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    open_browser()
    driver = connect_browser("https://www.thaiticketmajor.com/concert/smash-into-pieces-armaheaven-prophecy-live-in-bangkok.html")
    # login('bluebus.boss@gmail.com','boss1234')
    detail = get_event(driver)
    print(detail)

    
