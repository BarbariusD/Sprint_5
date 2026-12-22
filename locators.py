from selenium.webdriver.common.by import By

# главная страница

login_into_account_button = (By.XPATH, "//button[text()='Войти в аккаунт']") # Кнопка "Войти в аккаунт"
account_button = (By.XPATH, "//p[text()='Личный Кабинет']") # Кнопка "Личный кабинет"
logo_button = (By.XPATH, "//a[@href='/']") # Кнопка лого сайта

# страница авторизации

login_email_input = (By.XPATH, "//input[@type='text']") # Поле "Email"
login_password_input = (By.XPATH, "//input[@type='password']") # Поле "Пароль"
login_button = (By.XPATH, "//button[text()='Войти']") # Кнопка "Войти"
sign_up_button = (By.XPATH, "//a[@href='/register']") # Кнопка "Зарегистрироваться"
forgot_password_button = (By.XPATH, "//a[@href='/forgot-password']") # Кнопка "Восстановить пароль"

# страница восстановления пароля

login_button_forgot_password = (By.XPATH, "//a[@href='/login']") # Кнопка "Войти"

# страница регистрации

sign_up_name_input = (By.XPATH, "//label[text()='Имя']/../input") # Поле "Имя"
sign_up_email_input = (By.XPATH, "//label[text()='Email']/../input") # Поле "Email"
sign_up_password_input = (By.XPATH, "//input[@type='password']") # Поле "Пароль"
register_button = (By.XPATH, "//button[text()='Зарегистрироваться']") # кнопка "Зарегистрироваться"
incorrect_password_error = (By.XPATH, "//p[text()='Некорректный пароль']") # Ошибка "Неккоретный пароль"
login_button_registration_form = (By.XPATH, "//a[@href = '/login']")

# страница личного кабинета

logout_button = (By.XPATH, "//button[text()='Выход']") # Кнопка "Выход"
constructor_button = (By.XPATH, "//p[text()='Конструктор']") # Кнопка "Конструктор"

# конструктор

bun_section_button = (By.XPATH, "//span[text()='Булки']") # Кнопка раздела "Булки"
sauces_section_button = (By.XPATH, "//span[text()='Соусы']") # Кнопка раздела "Соусы"
fillings_section_button = (By.XPATH, "//span[text()='Начинки']") # Кнопка раздела "Начинки"
bun_section_active = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]/span[text()='Булки']") # Активный раздел "Булки"
sauces_section_active = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]/span[text()='Соусы']") # Активный раздел "Соусы"
fillings_section_active = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]/span[text()='Начинки']") # Активный раздел "Начинки"
make_order_button = (By.XPATH, "//button[text()='Оформить заказ']") # Кнопка "Оформить заказ", активная при авторизированном аккаунте