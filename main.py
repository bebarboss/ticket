from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time
import random

def fast_click(driver, element):
    driver.execute_script("arguments[0].click();", element)

chrome_options = Options()
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 3)


# while True:
#     try:
#         driver.get("https://booking.thaiticketmajor.com/booking/3m/zones.php?query=450&rdId=80493")
#         button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".btn-red.btn-buynow.btn-item")))
#         fast_click(driver, button)

#         try:
#             label = driver.find_element(By.CSS_SELECTOR, "strong.label-txt")
#             fast_click(driver, label)
#         except NoSuchElementException:
#             pass

#         try:
#             button_1 = driver.find_element(By.ID, "btn_verify")
#             fast_click(driver, button_1)
#         except NoSuchElementException:
#             pass

#         break
#     except Exception as e:
#         print(f"ERROR เข้าเว็บหรือคลิกไม่ได้: {e}, ลองใหม่อีกครั้ง\n")
#         time.sleep(1)
#         driver.refresh()


while True:
    try:
        driver.get("https://booking.thaiticketmajor.com/booking/3m/zones.php?query=450&rdId=80493")
        area = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'area[href*="#fixed.php#A"]'))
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
        print(f"ERROR เข้าเว็บหรือคลิกไม่ได้:, ลองใหม่อีกครั้ง")
        time.sleep(1)


# 🔁 ลูปเลือกที่นั่ง
seat_count = 1
selected_count = 0
while True:
    try:
        table = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "tableseats"))
        )
        seats = table.find_elements(By.CSS_SELECTOR, "div.seatuncheck")
        random.shuffle(seats)  # สุ่มที่นั่ง

        for seat_div in seats:
            seat_id = seat_div.get_attribute("id")
            try:
                fast_click(driver, seat_div)
                print(f"🪑 เลือกที่นั่ง: {seat_id}")
                selected_count += 1
                if selected_count >= seat_count:
                    break
            except Exception as e:
                print(f"❌ คลิกที่นั่ง {seat_id} ไม่ได้: {e}")
                continue

        if selected_count == 0:
            print("❗ ไม่มีที่นั่งว่างเลย -> refresh 10s")
            time.sleep(5)
            driver.refresh()
            continue

    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดตอนเลือกที่นั่ง")
        driver.refresh()
        continue

    # 🔁 ตรวจสอบว่าที่นั่งถูกเลือกสำเร็จ + จัดการ popup
    try:
        seat_selected = driver.find_element(By.ID, "seat_m_selected").text.strip()
        if seat_selected:
            print(f"✅ ที่นั่งถูกเลือก: {seat_selected} -> กด Submit")
            button_submit = driver.find_element(By.CSS_SELECTOR, ".btn-red.btn-main-action.w-auto.right")
            fast_click(driver, button_submit)

            # 🔁 ตรวจสอบ popup ถ้ามีให้ refresh และเริ่มใหม่
            try:
                WebDriverWait(driver, 3).until(
                    EC.invisibility_of_element_located((By.CSS_SELECTOR, ".popup.popup-content.popup-l"))
                )
            except TimeoutException:
                print("⚠️ เจอ popup หลัง Submit -> refresh")
                button_close = driver.find_element(By.CSS_SELECTOR, ".btn-red w-auto")
                button_close.click()
                selected_count = 0
                continue

            print("🎉 กด Submit สำเร็จ!")
            break
        else:
            print("❗ ยังไม่มีที่นั่งถูกเลือก -> refresh")

            driver.refresh()
            time.sleep(3)
            selected_count = 0

    except Exception as e:
        print(f"❌ ไม่พบปุ่ม Submit หรือที่นั่ง")
        driver.refresh()
        selected_count = 0
