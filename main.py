import os

scripts=[
    "scrappers/match_list_scraper.py",
    "scrappers/match_info_scraper.py",
    "scrappers/squads_scraper.py",
    "scrappers/live_scraper.py",
    "scrappers/scorecard_scraper.py"
]

for script in scripts:

    print(f"\nRunning {script}")

    os.system(f"python {script}")