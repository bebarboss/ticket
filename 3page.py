import threading
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

# ----- ฟังก์ชันหลักสำหรับแต่ละ instance -----
def run_instance(debug_port):
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", f"127.0.0.1:{debug_port}")
    driver = webdriver.Chrome(options=chrome_options)
    wait = WebDriverWait(driver, 10)

    # 🔁 พยายามเข้าหน้า event และกดซื้อ
    while True:
        try:
            driver.get("https://www.thaiticketmajor.com/performance/memoir-of-rati-the-first-chapter.html")
            button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".btn-red.btn-buynow.btn-item")))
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

            break
        except Exception as e:
            print(f"[{debug_port}] ❌ ERROR เข้าเว็บหรือคลิกไม่ได้: {e}, ลองใหม่อีกครั้ง")
            time.sleep(1)
            driver.refresh()

    # 🔍 เลือกโซนที่ต้องการ
    try:
        area = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'area[href*="#fixed.php#B"]'))
        )
        driver.execute_script("""
            let event = new MouseEvent('click', {
                view: window,
                bubbles: true,
                cancelable: true
            });
            arguments[0].dispatchEvent(event);
        """, area)
    except Exception as e:
        print(f"[{debug_port}] ❌ ไม่สามารถเลือกโซน: {e}")
        return

    # 🎯 ลองสุ่มเลือกที่นั่ง
    seat_count = 1
    selected_count = 0
    while True:
        try:
            table = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "tableseats"))
            )
            rows = table.find_elements(By.TAG_NAME, "tr")

            for row in rows:
                seats = row.find_elements(By.TAG_NAME, "td")
                for seat in seats:
                    try:
                        seat_div = seat.find_element(By.CSS_SELECTOR, "div.seatuncheck")
                        seat_id = seat_div.get_attribute("id")
                        print(f"[{debug_port}] เลือกที่นั่ง: {seat_id}")
                        seat_div.click()
                        selected_count += 1
                        if selected_count >= seat_count:
                            raise StopIteration
                    except NoSuchElementException:
                        continue
        except StopIteration:
            pass
        except Exception as e:
            print(f"[{debug_port}] ❌ เกิดข้อผิดพลาดตอนเลือกโซน/ที่นั่ง: {e}")

        try:
            seat_selected = driver.find_element(By.ID, "seat_m_selected").text.strip()
            if seat_selected:
                print(f"[{debug_port}] ✅ ที่นั่งถูกเลือก: {seat_selected} -> กด Submit")

                try:
                    # ถ้าเจอ popup ให้ refresh แล้ววนเลือกที่นั่งใหม่
                    WebDriverWait(driver, 3).until(
                        EC.invisibility_of_element_located((By.CSS_SELECTOR, ".popup.popup-content.popup-l"))
                    )
                except:
                    print(f"[{debug_port}] ⚠️ เจอ popup เด้ง -> refresh หน้าเว็บและวนลูปใหม่")
                    driver.refresh()
                    selected_count = 0
                    continue

                button_submit = driver.find_element(By.CSS_SELECTOR, ".btn-red.btn-main-action.w-auto.right")
                button_submit.click()
                print(f"[{debug_port}] 🎉 กด Submit สำเร็จ")
                break
            else:
                print(f"[{debug_port}] ❗ ยังไม่มีที่นั่งถูกเลือก -> refresh และสุ่มใหม่")
                driver.refresh()
                selected_count = 0
        except Exception as e:
            print(f"[{debug_port}] ❌ ไม่พบข้อมูลที่นั่งหรือ Submit: {e}")
            driver.refresh()
            selected_count = 0


# ----- เริ่มรันหลาย instance -----
ports = [9222, 9223, 9224]
threads = []

for port in ports:
    t = threading.Thread(target=run_instance, args=(port,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()
