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
    scorecard_collection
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
    SCORECARD_TAB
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
                SCORECARD_TAB
            )

            if clicked:
                logger.info(
                    "Scorecard Tab Clicked"
                )
            else:
                logger.warning(
                    "Scorecard Tab Not Found"
                )

            wait_for_page(driver, 5)

            page_text=get_page_text(
                driver
            )

            scorecard_data={
                "match_id": match.get(
                    "match_id"
                ),
                "match_url": url,
                "scorecard_text": page_text
            }

            result=scorecard_collection.update_one(
                {"match_url": url},
                {"$set": scorecard_data},
                upsert=True
            )

            logger.info(
                f"Scorecard Saved | Matched={result.matched_count} Modified={result.modified_count}"
            )

        except Exception as e:

            logger.error(
                f"Error processing {url}: {e}"
            )

finally:

    driver.quit()

    logger.info(
        "Scorecard Scraper Finished Successfully"
    )