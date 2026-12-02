from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import url
from locators import bun_section_button, sauces_section_button, fillings_section_button, bun_section_active, sauces_section_active, fillings_section_active


class TestConstructor:

    def test_switch_to_bun_section_successful(self, driver):
        driver.get(url)
            
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_button))

        driver.find_element(*sauces_section_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(sauces_section_active))

        driver.find_element(*bun_section_button).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_active))
        assert driver.find_element(*bun_section_active).is_displayed()



    def test_switch_to_sauces_section_successful(self, driver):
        driver.get(url)

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_button))
    
        driver.find_element(*sauces_section_button).click()
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(sauces_section_active))
        assert driver.find_element(*sauces_section_active).is_displayed()


    def test_switch_to_fillings_section_successful(self, driver):
        driver.get(url)
    
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_button))
        
        driver.find_element(*fillings_section_button).click()
        
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(fillings_section_active))
        assert driver.find_element(*fillings_section_active).is_displayed()