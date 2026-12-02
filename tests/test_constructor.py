from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import bun_section_button, sauces_section_button, fillings_section_button, bun_section_active, sauces_section_active, fillings_section_active


def test_switch_to_bun_section_successful(driver):
    driver.get('https://stellarburgers.education-services.ru/')
            
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_button))

    driver.find_element(*sauces_section_button).click()

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(sauces_section_active))

    driver.find_element(*bun_section_button).click()

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_active))
    assert driver.find_element(*bun_section_active).is_displayed()



def test_switch_to_sauces_section_successful(driver):
    driver.get('https://stellarburgers.education-services.ru/')

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_button))
    
    driver.find_element(*sauces_section_button).click()
    
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(sauces_section_active))
    assert driver.find_element(*sauces_section_active).is_displayed()


def test_switch_to_fillings_section_successful(driver):
    driver.get('https://stellarburgers.education-services.ru/')
    
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(bun_section_button))
        
    driver.find_element(*fillings_section_button).click()
        
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(fillings_section_active))
    assert driver.find_element(*fillings_section_active).is_displayed()