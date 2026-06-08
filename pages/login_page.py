from locators import MainPageLocators, LoginPageLocators
from pages.base_page import BasePage
import allure
from utils.urls import *


class LoginPage(BasePage):
    
    @allure.step('Ввод полученного при регистрации логина и пароля и ожидание загрузки главной страницы')
    def login(self, email, password):
        self.send_keys_to_element(LoginPageLocators.EMAIL_FIELD, email)
        self.send_keys_to_element(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.ENTER_BUTTON)
        self.wait_for_element_visible(MainPageLocators.BURGER_HEADER)