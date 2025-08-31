from playwright.sync_api import sync_playwright
import time

targetlink = 'https://www.eventpop.me/e/98590/violettewautiersoverydramatic'


def setup(link):
    browser = p.chromium.launch(channel="msedge", headless=False)
    page = browser.new_page()
    page.goto(link)
    return page

def login(page,email,password):
    page.click("button.open-signin-modal")
    page.fill("#user_email", email)
    page.fill("#user_password", password)
    page.click("button.btn.btn-primary.btn-block")
    print('login')
    return page

with sync_playwright() as p:
    page = setup("https://www.eventpop.me/")
    login(page,'bluebus.boss@gmail.com','boss1234')
    page.goto(f'{targetlink}#event-showtimes-section')
    page.click("a.choose-showtime")
    page.wait_for_selector("div.seat-zoom-view-control button.btn.zoom.zoomed")
    page.click("div.seat-zoom-view-control button.btn.zoom.zoomed")



    input("กด Enter เพื่อปิด browser...")
