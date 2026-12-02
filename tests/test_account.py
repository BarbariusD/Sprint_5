from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import email, password, url
from locators import login_into_account_button, login_email_input, login_password_input, login_button, account_button, logout_button, constructor_button, logo_button, make_order_button


class TestAccount:

    def test_transition_to_account_successful(self, driver):
        driver.get(url)
        driver.find_element(*login_into_account_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))
        
        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(account_button))
            
        driver.find_element(*account_button).click()
            
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(logout_button))
        assert driver.find_element(*logout_button).is_displayed()
    


    def test_transition_to_constructor_from_account_through_contructor_button_successful(self, driver):
        driver.get(url)
        driver.find_element(*login_into_account_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))
    
        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(account_button))
        
        driver.find_element(*account_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(logout_button))

        driver.find_element(*constructor_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(make_order_button))
        assert driver.find_element(*make_order_button).is_displayed()



    def test_transition_to_constructor_from_account_through_logo_successful(self, driver):
        driver.get(url)
        driver.find_element(*login_into_account_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))
    
        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(account_button))
        
        driver.find_element(*account_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(logout_button))

        driver.find_element(*logo_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(make_order_button))
        assert driver.find_element(*make_order_button).is_displayed()



    def test_logout_from_account_successful(self, driver):
        driver.get(url)
        driver.find_element(*login_into_account_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(login_button))
        
        driver.find_element(*login_email_input).send_keys(email)
        driver.find_element(*login_password_input).send_keys(password)
        driver.find_element(*login_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(account_button))
            
        driver.find_element(*account_button).click()
            
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(logout_button))

        driver.find_element(*logout_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/login'))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
