import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from database.mongodb import (
    matches_collection,
    squads_collection
)

from utils.driver import get_driver
from utils.logger import logger
from utils.helpers import (
    click_tab,
    get_page_text,
    wait_for_page
)
from utils.config import (
    PAGE_LOAD_WAIT,
    MATCH_INFO_TAB
)

driver=get_driver()

try:

    matches=matches_collection.find()

    for match in matches:

        url=match.get("match_url")

        if not url:
            continue

        logger.info(
            f"Processing: {url}"
        )

        try:

            driver.get(url)

            wait_for_page(
                driver,
                PAGE_LOAD_WAIT
            )

            clicked=click_tab(
                driver,
                MATCH_INFO_TAB
            )

            if clicked:
                logger.info(
                    "Match Info Tab Clicked"
                )
            else:
                logger.warning(
                    "Match Info Tab Not Found"
                )

            wait_for_page(driver, 5)

            page_text=get_page_text(
                driver
            )

            squad_data={
                "match_id": match.get(
                    "match_id"
                ),
                "match_url": url,
                "squad_text": page_text
            }

            result = squads_collection.update_one(
                {"match_url": url},
                {"$set": squad_data},
                upsert=True
            )

            logger.info(
                f"Squad Data Saved | Matched={result.matched_count} Modified={result.modified_count}"
            )

        except Exception as e:

            logger.error(
                f"Error processing {url}: {e}"
            )

finally:

    driver.quit()

    logger.info(
        "Squads Scraper Finished Successfully"
    )