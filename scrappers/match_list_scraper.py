import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from database.mongodb import matches_collection

from utils.driver import get_driver
from utils.logger import logger
from utils.helpers import wait_for_page
from utils.config import (
    BASE_URL,
    PAGE_LOAD_WAIT
)

from selenium.webdriver.common.by import By

driver=get_driver()

try:

    logger.info(
        "Opening CREX Schedule Page"
    )

    driver.get(BASE_URL)

    wait_for_page(
        driver,
        PAGE_LOAD_WAIT
    )

    links=driver.find_elements(
        By.TAG_NAME,
        "a"
    )

    saved_count=0

    for link in links:

        try:

            href=link.get_attribute(
                "href"
            )

            if (
                href and
                "/cricket-live-score/" in href
            ):

                match_id=href.split("-")[-1]

                match_data={
                    "match_id": match_id,
                    "match_url": href
                }

                result=matches_collection.update_one(
                    {"match_url": href},
                    {"$set": match_data},
                    upsert=True
                )

                saved_count+=1

                logger.info(
                    f"Saved Match: {match_id}"
                )

        except Exception as e:

            logger.error(
                f"Error processing link: {e}"
            )

    logger.info(
        f"Total Matches Saved: {saved_count}"
    )

except Exception as e:

    logger.error(
        f"Match List Scraper Failed: {e}"
    )

finally:

    driver.quit()

    logger.info(
        "Match List Scraper Finished Successfully"
    )