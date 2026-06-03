from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def get_driver():

    options=Options()

    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    options.page_load_strategy="eager"

    driver=webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    return driver