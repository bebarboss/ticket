from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time

def fast_click(driver, element):
    driver.execute_script("arguments[0].click();", element)
      
chrome_options = Options()
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 5)

# -------- STEP 1: คลิก AREA --------
while True:
    try:
        driver.get("https://booking.thaiticketmajor.com/booking/3m/zones.php?rdId=80867&k=40e0ce8abc662ad8d6a7b5f1d1a0e297b3036980&tk=7bec2741e38da29398a34ed6c93bb931c43c2bf74be77dbc249e652564e944e5&query=639")
        area = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'area[href="#festival.php#M1V"]'))
        )
        driver.execute_script("""
            let event = new MouseEvent('click', {
                view: window,
                bubbles: true,
                cancelable: true
            });
            arguments[0].dispatchEvent(event);
        """, area)
        break
    except Exception as e:
        print("ERROR เข้าเว็บหรือคลิกไม่ได้, ลองใหม่อีกครั้ง")
        time.sleep(1)

# -------- STEP 2: เลือก DROPDOWN --------
try:
    dropdown = wait.until(EC.presence_of_element_located((By.ID, "book_cnt")))
    select = Select(dropdown)

    while True:
        # เลือกค่า 1
        select.select_by_value("1")
        time.sleep(0.3)  # รอ JS หน้าเว็บอัพเดต

        try:
            seat_selected = driver.find_element(By.ID, "seat_m_selected").text.strip()
            print(f"seat_m_selected = {seat_selected}")

            if seat_selected == "1":
                print("✅ ได้บัตร 1 ใบแล้ว")
                break
        except NoSuchElementException:
            print("ยังหา seat_m_selected ไม่เจอ ลองใหม่...")

except TimeoutException:
    print("หา dropdown book_cnt ไม่เจอ")
