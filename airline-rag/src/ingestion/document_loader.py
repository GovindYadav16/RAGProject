import os
from typing import List

from src.config.settings import config


def get_raw_pdf_paths() -> List[str]:
    """
    Return full paths to all PDF files in the raw data directory.
    Directory is controlled via DATA_RAW_DIR in .env.
    """
    raw_dir = config.data.raw_dir
    abs_raw_dir = os.path.abspath(raw_dir)

    if not os.path.isdir(abs_raw_dir):
        raise FileNotFoundError(f"Raw data directory not found: {abs_raw_dir}")

    return [
        os.path.join(abs_raw_dir, f)
        for f in os.listdir(abs_raw_dir)
        if f.lower().endswith(".pdf")
    ]
