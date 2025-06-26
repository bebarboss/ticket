# & "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\ChromeProfile"

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import time

chrome_options = Options()
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.thaiticketmajor.com/performance/memoir-of-rati-the-first-chapter.html")
button = driver.find_element(By.CSS_SELECTOR, ".btn-red.btn-buynow.btn-item")
button.click()
try:
    label = driver.find_element(By.CSS_SELECTOR, "strong.label-txt")
    label.click()
except NoSuchElementException:
    pass
try:
    button_1 = driver.find_element(By.ID, "btn_verify")
    button_1.click()
except NoSuchElementException:
    pass

area = driver.find_element(By.CSS_SELECTOR, 'area[href*="#fixed.php#B"]')
driver.execute_script("""
    let event = new MouseEvent('click', {
        view: window,
        bubbles: true,
        cancelable: true
    });
    arguments[0].dispatchEvent(event);
""", area)
# seats = driver.find_elements(By.CSS_SELECTOR, 'td[title^="EE-"] .seatuncheck')

# for seat in seats[:1]:  # ใส่จำนวน
#     print("คลิกที่:", seat.get_attribute("id"))
#     seat.click()
seat_count = 1 # จำนวนที่นั่งที่ต้องการเลือก
selected_count = 0

table = driver.find_element(By.ID, "tableseats")
rows = table.find_elements(By.TAG_NAME, "tr")

for row in rows:
    seats = row.find_elements(By.TAG_NAME, "td")
    for seat in seats:
        try:
            seat_div = seat.find_element(By.CSS_SELECTOR, "div.seatuncheck")
        except NoSuchElementException:
            continue 
        seat_id = seat_div.get_attribute("id")
        print(f"เลือกที่นั่ง: {seat_id}")
        seat_div.click()
        selected_count += 1
        if selected_count >= seat_count:
            break 
    if selected_count >= seat_count:
        break
try:
    seat_selected = driver.find_element(By.ID, "seat_m_selected").text.strip()
    if seat_selected:
        print(f"ที่นั่งถูกเลือก: {seat_selected} กด submit ได้เลย")
        button_submit = driver.find_element(By.CSS_SELECTOR, ".btn-red.btn-main-action.w-auto.right")
        button_submit.click()
    else:
        print("ยังไม่มีที่นั่งถูกเลือก ไม่กด submit")
except NoSuchElementException:
    print("ไม่พบ element ที่แสดงที่นั่งที่เลือก ไม่กด submit")


