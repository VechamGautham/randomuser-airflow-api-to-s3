# User.py
import logging
from datetime import datetime
import requests
import pandas as pd

# constants
USER_COUNT = 100
NATIONALITY = "US"
RESP_FORMAT = "json"
BUCKET_NAME = "my-airflow-project-1"

timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
csv_file = f"s3://{BUCKET_NAME}/user_data_{timestamp}.csv"

def user_api():
    try:
        api_url = (
            f"https://randomuser.me/api/?results={USER_COUNT}"
            f"&nat={NATIONALITY}&format={RESP_FORMAT}"
        )
        resp = requests.get(api_url, timeout=30)
        resp.raise_for_status()
        data = resp.json()

        users = []
        for u in data["results"]:
            users.append(
                {
                    "FirstName": u["name"]["first"],
                    "LastName": u["name"]["last"],
                    "Gender": u["gender"],
                    "Country": u["location"]["country"],
                    "State": u["location"]["state"],
                    "UserName": u["login"]["username"],
                    "Email": u["email"],
                }
            )

        df = pd.DataFrame(users)
        df.insert(0, "INDEX", range(1, len(df) + 1))

        # requires s3fs installed and EC2 IAM role with S3 write
        df.to_csv(csv_file, index=False)
        logging.info("Wrote %d rows to %s", len(df), csv_file)

    except Exception as e:
        logging.error("An error occurred: %s", str(e))
        raise