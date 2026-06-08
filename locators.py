from selenium.webdriver.common.by import By


class BasePageLocators:
    BASE_CONSTRUCTOR_BUTTON = [By.XPATH, '//p[text()="Конструктор"]']
    BASE_ORDER_BUTTON = [By.XPATH, '//p[text()="Лента Заказов"]']

class OrderPageLocators:
    FEED_HEADER = [By.XPATH, '//h1[text()="Лента заказов"]']
    ORDER_IN_PROGRESS = [By.XPATH, '//ul[contains(@class,"OrderFeed_orderListReady__1YFem")]/li']
    COMPLETED_EVER = [By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p']
    COMPLETED_TODAY = [By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p']

class MainPageLocators:
    BURGER_HEADER = [By.XPATH, '//h1[text()="Соберите бургер"]']
    BUN_INGREDIENT = [By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]']
    INGREDIENT_DETAILS = [By.XPATH, "//section[contains(@class,'Modal_modal_opened')]//p[text()='Флюоресцентная булка R2-D3']"]
    DETAILS_CLOSE_BUTTON = [By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4 button"]
    DROP_BUN_SPOT = [By.XPATH, '//span[text()="Перетяните булочку сюда (верх)"]']
    BUN_COUNT = [By.CSS_SELECTOR, "a[href='/ingredient/61c0c5a71d1f82001bdaaa6d'] p.counter_counter__num__3nue1"]
    MAKE_ORDER = [By.XPATH, '//button[text()="Оформить заказ"]']
    ORDER_WINDOW_CLOSE_BUTTON = [By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4 .Modal_modal__close__TnseK"]
    ORDER_NUMBER = [By.CSS_SELECTOR, "section.Modal_modal_opened__3ISw4 .Modal_modal__title_shadow__3ikwq"]

class RegisterPageLocators:
    NAME_FIELD = [By.XPATH, '//label[text()="Имя"]/following-sibling::input']
    EMAIL_FIELD = [By.XPATH, '//label[text()="Email"]/following-sibling::input']
    PASSWORD_FIELD = [By.XPATH, '//input[@type="password"]']
    REGISTER_BUTTON = [By.XPATH, '//button[text()="Зарегистрироваться"]']

class LoginPageLocators:
    ENTER_BUTTON = [By.XPATH, '//button[text()="Войти"]']
    EMAIL_FIELD = [By.XPATH, '//input[@type="text"]']
    PASSWORD_FIELD = [By.XPATH, '//input[@type="password"]']

