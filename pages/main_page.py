from locators import MainPageLocators, BasePageLocators, OrderPageLocators
from pages.base_page import BasePage
import allure
from utils.urls import *


class MainPage(BasePage):

    @allure.step('Открытие главной страницы и ожидание загрузки страницы')       
    def open_main_page(self):
        self.open_page(BASE_URL) 
        return self.wait_for_element_visible(MainPageLocators.BURGER_HEADER)   

    @allure.step('Клик по ингредиенту "Флюоресцентная булка" и ожидание загрузки деталей ингредиента')
    def click_bun_button(self):
        self.click_element(MainPageLocators.BUN_INGREDIENT)
        return self.wait_for_element_visible(MainPageLocators.INGREDIENT_DETAILS)

    @allure.step('Клик по кнопке "Лента заказов" и ожидание загрузки страницы')
    def click_feed_button(self):
        self.click_element(BasePageLocators.BASE_ORDER_BUTTON)
        return self.wait_for_element_visible(OrderPageLocators.FEED_HEADER)

    @allure.step('Клик по кнопке закрытия окна с деталями ингредиента и ожидание закрытия окна')
    def click_ingredient_close_button(self):
        self.click_element(MainPageLocators.DETAILS_CLOSE_BUTTON)
        return self.wait_for_element_invisible(MainPageLocators.INGREDIENT_DETAILS)

    @allure.step('Добавление булки в заказ')
    def add_bun_to_basket(self):
        self.add_ingredient_to_basket(MainPageLocators.BUN_INGREDIENT)

    @allure.step('Получение текста счётчика ингредиентов')
    def get_ingredient_counter_text(self):
        return self.get_text(MainPageLocators.BUN_COUNT)
    
    @allure.step('Клик по кнопке "Оформить заказ"')
    def make_order(self):
        self.click_element(MainPageLocators.MAKE_ORDER)
        self.wait_for_element_clickable(MainPageLocators.ORDER_WINDOW_CLOSE_BUTTON)

    @allure.step('Ожидание появления заказа')
    def wait_for_order_in_work(self):
        self.wait_until_text_changes(MainPageLocators.ORDER_NUMBER, '9999')

    @allure.step('Ожидание появления заказа и получение номера заказа')
    def wait_for_and_get_order_number(self):
        self.wait_for_order_in_work()
        return self.get_text(MainPageLocators.ORDER_NUMBER)