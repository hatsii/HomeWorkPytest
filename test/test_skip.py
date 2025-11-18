from selene import browser, by, have
import pytest

@pytest.fixture(params=[
    (1920, 1080),
    (1366, 768),
    (390, 844),
    (414, 896),
])
def setup_browser(request):
    width, height = request.param
    browser.config.window_width = width
    browser.config.window_height = height

    if width > 900:
        device_type = "desktop"
    else:
        device_type = "mobile"

    yield device_type

    browser.quit()

def test_mobile(setup_browser):
    if setup_browser != "mobile":
        pytest.skip("Только для мобильных девайсов")
    browser.open("https://github.com/")
    browser.element("button.js-header-menu-toggle").click()
    browser.element(by.link_text("Sign up")).click()
    browser.should(have.url_containing("signup"))

def test_desktop(setup_browser):
    if setup_browser != "desktop":
        pytest.skip("Только для десктопа")
    browser.open("https://github.com/")
    browser.element(by.link_text("Sign up")).click()
    browser.should(have.url_containing("signup"))