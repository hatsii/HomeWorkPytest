from selene import browser, by, have
from selene.support.shared import browser
import pytest


@pytest.fixture()
def setup_desktop_device():
    browser.config.window_width = 1920
    browser.config.window_height = 1080

    yield
    browser.quit()


@pytest.fixture()
def setup_mobile_device():
    browser.config.window_width = 844
    browser.config.window_height = 390

    yield
    browser.quit()


def test_desktop(setup_desktop_device):
    browser.open("https://github.com/")
    browser.element(by.link_text("Sign up")).click()
    browser.should(have.url_containing("signup"))

def test_mobile(setup_mobile_device):
    browser.open("https://github.com/")
    browser.element("button.js-header-menu-toggle").click()
    browser.element(by.link_text("Sign up")).click()
    browser.should(have.url_containing("signup"))