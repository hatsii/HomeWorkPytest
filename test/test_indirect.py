import pytest
from selene import browser, by, have


@pytest.fixture
def device(request):
    browser.quit()

    width, height = request.param
    browser.config.window_width = width
    browser.config.window_height = height

    yield
    browser.quit()

@pytest.mark.parametrize(
    "device",
    [(1920, 1080), (1366, 768)],
    indirect=True
)
def test_desktop_indirect(device):
    browser.open("https://github.com/")

    browser.element(by.link_text("Sign up")).click()

    browser.should(have.url_containing("signup"))


@pytest.mark.parametrize(
    "device",
    [(390, 844), (414, 896)],
    indirect=True
)
def test_mobile_indirect(device):
    browser.open("https://github.com/")

    browser.element("button.js-header-menu-toggle").click()
    browser.element(by.link_text("Sign up")).click()

    browser.should(have.url_containing("signup"))
