# Author        :   Ramjan Raeen
# Date          :   2026-01-24
# Purpose       :   Main function to connect with database and execute report.

from config import Databaseconfig
from pathlib import Path
from dotenv import load_dotenv

def run_report():
    # Steps
    # 1. Read config file
    # 2. Connect with Database
    # 3. Generate Query
    # 4. Execute Query
    # 5. Generate Final spreadsheet report

    env_path = Path(__file__).resolve().parent / '.env'
    print(f"env_path: {env_path}")
    load_dotenv(env_path)
    config = Databaseconfig()
    print(config.host)
    


run_report()
