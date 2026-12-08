from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
import time
import random


chrome_options = Options()
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 3)

link = "https://www.allticket.com/event/ConlabFestX"
zone = 'Early'

while True:
    # try:
    #     driver.get(link)
    #     button_buy = WebDriverWait(driver, 20).until(
    #         EC.element_to_be_clickable(
    #             (By.CSS_SELECTOR, "#buttonWrapper > button.btn.btn-atk-primary")
    #         )
    #     )
    #     button_buy.click()

    # except Exception :
    #     pass

    try:
        ratio_date =  WebDriverWait(driver, 3).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "label.custom-control-label.R1[for='0']")
        )
        )
        ratio_dates=ratio_date.text.split()
        print(ratio_dates)
        ratio_date.click()

        area_locator = (By.CSS_SELECTOR,f"area[class^='p_{zone}'][data-zone^='{zone}']")
        seat_area = wait.until(EC.presence_of_element_located(area_locator))
        driver.execute_script("arguments[0].click();", seat_area)
    
        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "svg.seat.available")))
        available_seats = driver.find_elements(By.CSS_SELECTOR, "svg.seat.available")
        random.shuffle(available_seats)
    except Exception :
        actions = ActionChains(driver)
        actions.send_keys(Keys.ESCAPE).perform()
        continue

    for seat_svg in available_seats:
        try:
            seat_no = seat_svg.find_element(By.CSS_SELECTOR, "text.seat-position").text
            print(f"Trying seat number: {seat_no}")
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", seat_svg)
            time.sleep(1)
            driver.execute_script("""
            var element = arguments[0];
            var event = new MouseEvent('click', {
            view: window,
            bubbles: true,
            cancelable: true
            });
            element.dispatchEvent(event);""", seat_svg)
            time.sleep(2)
            seat_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.col-result.ng-tns-c8-1.ng-star-inserted")))
            seat_text = seat_element.text.strip()
            print(f"Selected seat(s): {seat_text}")
            booking_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-book.mt-3.ng-tns-c8-5.ng-star-inserted")))
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", booking_btn)
            try:
                ActionChains(driver).move_to_element(booking_btn).click().perform()
            except Exception:
                driver.execute_script("arguments[0].click();", booking_btn)
            try:
                bth_btn = WebDriverWait(driver, 8).until(
                    EC.element_to_be_clickable(
                        (By.XPATH, "//button[contains(.,'Back to Home')]")
                    )
                )
                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", bth_btn)
                driver.execute_script("arguments[0].click();", bth_btn)
                print("back to home")
                time.sleep(2)
                break
            except Exception:
                print("กดปุ่ม Booking สำเร็จ")
                sticky_div = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "sticky")))
                rows = sticky_div.find_elements(By.CSS_SELECTOR, "div.row.d-flex.align-items-center")
                for row in rows:
                    try:
                        type_text = row.find_element(By.CSS_SELECTOR, "div.col-6.col-md-7, div.col-6.col-md-8").text.strip()
                        price_text = row.find_element(By.CSS_SELECTOR, "div.col-6.col-md-4, div.col-6.col-md-5, div.col-6.text-right").text.strip()
                        print(f"ประเภท/Type: {type_text} | ราคา/Price: {price_text}")
                    except Exception as e:
                        print(f"Error reading a row: {e}")
                exit(0)


        except Exception as e:
            print(f"Failed to select seat: {e}")