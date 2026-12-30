"""Download the original Ballyhaise daily weather observations."""

from http.client import HTTPException
from pathlib import Path
from urllib.request import urlopen

URL = "https://clidata.met.ie/cli/climate_data/webdata/dly675.csv"
DESTINATION = Path(__file__).resolve().parents[1] / "data" / "raw" / "dly675.csv"


def main() -> None:
    if DESTINATION.is_file():
        print(f"Already downloaded: {DESTINATION}")
        return

    with urlopen(URL, timeout=30) as response:
        if response.headers.get_content_type() == "text/html":
            raise ValueError("Received HTML instead of a CSV file.")
        data = response.read()

    if (
        not data.startswith(b"Station Name: BALLYHAISE")
        or b"date,ind,maxtp," not in data
    ):
        raise ValueError("Expected a Ballyhaise weather file.")

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    temporary = DESTINATION.with_suffix(".csv.part")
    temporary.write_bytes(data)
    temporary.replace(DESTINATION)
    print(f"Saved {DESTINATION}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, HTTPException, ValueError) as error:
        raise SystemExit(f"Download failed: {error}") from error
