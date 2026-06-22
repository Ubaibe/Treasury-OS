import json
import os
from datetime import datetime

from utils.walrus_tools import (
    upload_to_walrus,
    read_blob,
    delete_temp
)

INDEX_FILE = "memory/wallet_index.json"


def save_report(address, report):

    entry = {
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "report": report
    }

    # Create temporary text file
    with open(
        "temp_report.txt",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            entry,
            f,
            indent=4
        )

    blob_id = upload_to_walrus(
        "temp_report.txt"
    )

    delete_temp()

    if blob_id is None:
        return

    index = {}

    if os.path.exists(INDEX_FILE):

        with open(
            INDEX_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            try:
                index = json.load(f)
            except Exception:
                index = {}

    if address not in index:
        index[address] = []

    index[address].append(blob_id)

    with open(
        INDEX_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            index,
            f,
            indent=4
        )


def load_reports(address):

    if not os.path.exists(INDEX_FILE):
        return []

    with open(
        INDEX_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        try:
            index = json.load(f)
        except Exception:
            index = {}

    if address not in index:
        return []

    history = []

    for blob_id in index[address]:

        try:

            content = read_blob(blob_id)

            entry = json.loads(content)

            history.append(entry)

        except Exception:

            continue

    return history