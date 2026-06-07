import allure
from utils.urls import *
from locators import MainPageLocators, BasePageLocators, OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
        
    @allure.step('Открытие страницы ленты заказов и ожидание загрузки страницы')       
    def open_feed_page(self):
        self.open_page(FEED_URL) 
        self.wait_for_element_visible(OrderPageLocators.FEED_HEADER) 

    @allure.step('Клик по кнопке "Конструктор" и ожидание загрузки страницы')
    def click_constructor_button(self):
        self.click_element(BasePageLocators.BASE_CONSTRUCTOR_BUTTON)
        return self.wait_for_element_visible(MainPageLocators.BURGER_HEADER)

    @allure.step('Получить текст раздела "Выполнено за всё время"')
    def get_order_ever_counter_text(self):
        return self.get_text(OrderPageLocators.COMPLETED_EVER) 
    
    @allure.step('Получить текст раздела "Выполнено за сегодня"')
    def get_order_today_counter_text(self):
        return self.get_text(OrderPageLocators.COMPLETED_TODAY) 
    
    @allure.step('Дождаться появления заказа в разделе "В работе"')
    def wait_for_order_number_in_progress(self, order_number):
        return self.wait_until_text_contains(OrderPageLocators.ORDER_IN_PROGRESS, order_number)