from locators import RegisterPageLocators, LoginPageLocators
from pages.base_page import BasePage
from utils.helpers import generate_random_string
import allure
from utils.urls import *


class RegisterPage(BasePage):

    @allure.step('Загрузка страницы оформления заказа')
    def open_register_page(self):
        self.open_page(REGISTER_URL)
        self.wait_for_element_visible(RegisterPageLocators.REGISTER_BUTTON)

    @allure.step('Ввод в поле "Имя"')
    def set_name(self, name):
        self.send_keys_to_element(RegisterPageLocators.NAME_FIELD, name)

    @allure.step('Ввод в поле "Email"')
    def set_email(self, email):
        self.send_keys_to_element(RegisterPageLocators.EMAIL_FIELD, email)
        return email

    @allure.step('Ввод в поле "Пароль"')
    def set_password(self, password):
        self.send_keys_to_element(RegisterPageLocators.PASSWORD_FIELD, password)
        return password
    
    @allure.step('Регистрация нового пользователя с сохраненнием данных для логина')
    def register_user(self, name, email, password):
        self.set_name(name)
        self.set_email(email)
        self.set_password(password)
        self.click_element(RegisterPageLocators.REGISTER_BUTTON)
        self.wait_for_element_clickable(LoginPageLocators.ENTER_BUTTON)