from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import email, password, url
from locators import login_into_account_button, login_button, login_email_input, login_password_input, account_button, logout_button, login_button_registration_form, sign_up_button, forgot_password_button, login_button_forgot_password
                     

class TestLogin:
    def test_login_into_account_from_login_into_account_button_successful(self, driver):
        driver.get(url)
        driver.find_element(*login_into_account_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(login_button))

        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(account_button))
    
        driver.find_element(*account_button).click()
    
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(logout_button))
        assert driver.find_element(*logout_button).is_displayed()


    def test_login_into_account_from_account_button_successful(self, driver):
        driver.get(url)
        driver.find_element(*account_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))
    
        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
    
        WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(account_button))

        driver.find_element(*account_button).click()

        WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(logout_button))
        assert driver.find_element(*logout_button).is_displayed()


    def test_login_into_account_from_registration_form_successful(self, driver):
        driver.get(url)
        driver.find_element(*account_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(sign_up_button))

        driver.find_element(*sign_up_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button_registration_form))

        driver.find_element(*login_button_registration_form).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))

        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(account_button))
    
        driver.find_element(*account_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(logout_button))
        assert driver.find_element(*logout_button).is_displayed()


    def test_login_into_account_from_forget_password_form_successful(self, driver):
        driver.get(url)
        driver.find_element(*account_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(forgot_password_button))

        driver.find_element(*forgot_password_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button_forgot_password))

        driver.find_element(*login_button_forgot_password).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))

        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(account_button))
        
        driver.find_element(*account_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(logout_button))
        assert driver.find_element(*logout_button).is_displayed()
