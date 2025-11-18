from selene import browser, by, have
from selene.support.shared import browser
import pytest

@pytest.fixture(params=[])
def desktop_device(request):
    width, height = request.param

    browser.config.device_width = width
    browser.config.device_height = height

    yield
    browser.quit()

@pytest.fixture(params=[])
def mobile_device(request):
    width, height = request.param

    browser.config.device_width = width
    browser.config.device_height = height

    yield
    browser.quit()

@pytest.mark.parametrize("desktop_device", [(1920, 1080),(1366, 768)], indirect=True)
def test_desktop_indirect(desktop_device):

    browser.open("https://github.com/")
    browser.element(by.link_text("Sign up")).click()

    browser.should(have.url_containing("signup"))

@pytest.mark.parametrize("mobile_device", [(390, 844),(414, 896)], indirect=True)
def test_mobile_indirect(mobile_device):

    browser.open("https://github.com/")
    browser.element("button.js-header-menu-toggle").click()
    browser.element(by.link_text("Sign up")).click()

    browser.should(have.url_containing("signup"))