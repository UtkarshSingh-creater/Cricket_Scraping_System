import time
from selenium.webdriver.common.by import By


def wait_for_page(driver, seconds=1):
    time.sleep(seconds)


def get_page_text(driver):
    return driver.find_element(
        By.TAG_NAME,
        "body"
    ).text


def click_tab(driver, tab_name):

    elements = driver.find_elements(
        By.XPATH,
        "//*"
    )

    for element in elements:

        try:

            text = element.text.strip()

            if text.lower() == tab_name.lower():

                driver.execute_script(
                    "arguments[0].click();",
                    element
                )

                return True

        except Exception:
            pass

    return False