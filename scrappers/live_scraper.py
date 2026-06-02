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
    live_collection
)

from utils.driver import get_driver
from utils.logger import logger
from utils.helpers import get_page_text, wait_for_page
from utils.config import PAGE_LOAD_WAIT

driver=get_driver()

try:

    matches=matches_collection.find()

    for match in matches:

        url=match.get("match_url")

        if not url:
            continue

        logger.info(f"Processing: {url}")

        try:

            driver.get(url)

            wait_for_page(
                driver,
                PAGE_LOAD_WAIT
            )

            page_text=get_page_text(driver)

            live_data={
                "match_id": match.get("match_id"),
                "match_url": url,
                "live_text": page_text
            }

            result=live_collection.update_one(
                {"match_url": url},
                {"$set": live_data},
                upsert=True
            )

            logger.info(
                f"Live Data Saved | Matched={result.matched_count} Modified={result.modified_count}"
            )

        except Exception as e:

            logger.error(
                f"Error processing {url}: {e}"
            )

finally:

    driver.quit()

    logger.info(
        "Live Scraper Finished Successfully"
    )