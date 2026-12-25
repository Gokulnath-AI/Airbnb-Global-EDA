"""Download the dataset and record the exact file, size and date."""
import hashlib
import json
from datetime import datetime
from pathlib import Path

from kaggle.api.kaggle_api_extended import KaggleApi

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
RECORD = ROOT / "reports" / "download_record.json"
DATASET_SLUG = "ashishjangra27/airbnb-dataset"


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    RECORD.parent.mkdir(exist_ok=True)
    api = KaggleApi()
    api.authenticate()
    api.dataset_download_files(DATASET_SLUG, path=str(RAW_DIR), unzip=True, force=True)

    files = [
        {
            "file": p.name,
            "size_bytes": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        }
        for p in sorted(RAW_DIR.glob("*.csv"))
    ]
    if not files:
        raise SystemExit("No CSV file found after download.")

    # The first record is the team's reference; later downloads are compared with it.
    if RECORD.exists():
        same = json.loads(RECORD.read_text())["files"] == files
        print("Matches the team's data." if same else "WARNING: differs from the team's record.")
    else:
        record = {
            "dataset": DATASET_SLUG,
            "downloaded_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "files": files,
        }
        RECORD.write_text(json.dumps(record, indent=2))
    print(json.dumps(files, indent=2))


if __name__ == "__main__":
    main()
