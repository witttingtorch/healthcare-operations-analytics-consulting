"""
ETL Pipeline – Healthcare Operations Analytics
==============================================

Purpose
-------
Extract, transform, and load patient visit data into
an analytics-ready dataset.

This ETL follows consulting best practices:
- Deterministic and repeatable
- Explicit validation rules
- Clear logging
- Separation of concerns

All data is synthetically generated and HIPAA-safe.
"""

from __future__ import annotations

import logging
from pathlib import Path
import pandas as pd


# ------------------------------------------------------------
# Configuration
# ------------------------------------------------------------

RAW_DATA_PATH = Path("data/raw/patient_visits.csv")
PROCESSED_DATA_PATH = Path("data/processed/patient_visits.csv")

REQUIRED_COLUMNS = {
    "patient_id",
    "department",
    "provider_id",
    "admit_date",
    "discharge_date",
    "length_of_stay",
    "cost",
}

# ------------------------------------------------------------
# Logging setup
# ------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


# ------------------------------------------------------------
# Extract
# ------------------------------------------------------------

def extract() -> pd.DataFrame:
    """
    Extract raw patient visit data.

    Returns
    -------
    pd.DataFrame
        Raw patient visit records.
    """
    logger.info("Extracting raw patient visit data")

    df = pd.read_csv(
        RAW_DATA_PATH,
        parse_dates=["admit_date", "discharge_date"],
    )

    logger.info("Extracted %d records", len(df))
    return df


# ------------------------------------------------------------
# Transform
# ------------------------------------------------------------

def validate_schema(df: pd.DataFrame) -> None:
    """
    Validate required columns are present.
    """
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and transform patient visit data.

    Rules:
    - Remove invalid length of stay
    - Ensure cost is non-negative
    - Standardize department names
    """

    logger.info("Validating schema")
    validate_schema(df)

    logger.info("Cleaning data")

    df = df.copy()

    # Remove invalid stays
    df = df[df["length_of_stay"] > 0]

    # Remove invalid cost records
    df = df[df["cost"] >= 0]

    # Normalize department names
    df["department"] = df["department"].str.title()

    logger.info("Data cleaned: %d records remaining", len(df))
    return df


# ------------------------------------------------------------
# Load
# ------------------------------------------------------------

def load(df: pd.DataFrame) -> None:
    """
    Load processed data to analytics layer.
    """

    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(PROCESSED_DATA_PATH, index=False)

    logger.info(
        "Loaded processed data to %s",
        PROCESSED_DATA_PATH,
    )


# ------------------------------------------------------------
# Pipeline Runner
# ------------------------------------------------------------

def run_etl() -> None:
    """
    Execute the full ETL pipeline.
    """
    logger.info("Starting ETL pipeline")

    df_raw = extract()
    df_clean = transform(df_raw)
    load(df_clean)

    logger.info("ETL pipeline completed successfully")


# ------------------------------------------------------------
# Script execution
# ------------------------------------------------------------

if __name__ == "__main__":
    run_etl()
