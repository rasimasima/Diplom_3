import pytest
from selenium import webdriver
from utils.helpers import *


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()

    yield driver
    driver.quit()

@pytest.fixture
def user_data():
    return {
        'name': 'Hogwarts',
        'email': f'{generate_random_string(10)}@yandex.ru',
        'password': '7654321'
    }