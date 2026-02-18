from playwright.sync_api import expect

from pages.Dashboard_Page import Dashboard
from pages.Login_Page import LoginPage


def test_ValidLogin(page):
    login = LoginPage(page)
    login.enter_username("varshnipalanikumar@gmail.com")
    login.enter_password("Varsh@1995")
    login.click_SignIn()
    page.wait_for_load_state("networkidle")
    # Close popup if visible
    popup_close = page.locator("button.custom-close-button")
    if popup_close.is_visible():
        popup_close.click()
    expect(page.locator("p.header-name")).to_have_text("Dashboard")
    dashboard = Dashboard(page)
    dashboard.click_logout()

def test_InvalidEmail(page):
    login = LoginPage(page)
    login.enter_username("ccc")
    login.enter_password("")
    login.click_SignIn()
    expect(page.get_by_text("*Incorrect email!", exact=True)).to_be_visible()
    expect(page.get_by_text("Password required!", exact=True)).to_be_visible()

def test_InvalidPassword(page):
    login = LoginPage(page)
    login.enter_username("abc@gmail.com")
    login.enter_password("")
    login.click_SignIn()
    page.wait_for_load_state("networkidle")
    expect(page.get_by_text("Password required!", exact=True)).to_be_visible()

def test_Invalid_Username_password(page):
    login = LoginPage(page)
    login.enter_username("")
    login.enter_password("")
    login.click_SignIn()
    page.wait_for_load_state("networkidle")
    expect(page.get_by_text("*Incorrect email!", exact=True)).to_be_visible()
    expect(page.get_by_text("Email and password required!", exact=True)).to_be_visible()

