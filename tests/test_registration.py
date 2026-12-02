from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import url
from generators import generate_name, generate_email, generate_correct_password, generate_incorrect_password
from locators import account_button, sign_up_button, sign_up_name_input, sign_up_email_input, sign_up_password_input, register_button, incorrect_password_error


class TestRegistration:

    def test_successful_registration(self, driver):
        driver.get(url)
        driver.find_element(*account_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(sign_up_button))

        driver.find_element(*sign_up_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(sign_up_name_input))

        driver.find_element(*sign_up_name_input).send_keys(generate_name())
        driver.find_element(*sign_up_email_input).send_keys(generate_email())
        driver.find_element(*sign_up_password_input).send_keys(generate_correct_password())
        driver.find_element(*register_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(account_button))
        assert driver.find_element(*account_button)


    def test_unsuccessful_registration_with_incorrect_password(self, driver):
        driver.get(url)
        driver.find_element(*account_button).click()
    
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(sign_up_button))
    
        driver.find_element(*sign_up_button).click()
    
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(sign_up_name_input))
    
        driver.find_element(*sign_up_name_input).send_keys(generate_name())
        driver.find_element(*sign_up_email_input).send_keys(generate_email())
        driver.find_element(*sign_up_password_input).send_keys(generate_incorrect_password())
        driver.find_element(*register_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(incorrect_password_error))

        assert driver.find_element(*incorrect_password_error).is_displayed