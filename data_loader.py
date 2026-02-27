import pandas as pd
import os
import logging

def load_dataset(input_path):
    logger = logging.getLogger("mlops")
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    logger.info(f"Input file found: {input_path}")
    try:
        df = pd.read_csv(input_path)
    except pd.errors.ParserError:
        raise ValueError(f"File is not valid CSV format: {input_path}")
    logger.info(f"Dataset loaded: {len(df)} rows")
    return df

def validate_dataset(df):
    logger = logging.getLogger("mlops")
    if df.empty:
        raise ValueError("Input file is empty or contains no data rows")
    logger.info("DataFrame is not empty")
    if 'close' not in df.columns:
        raise ValueError(f"Required column 'close' not found. Available columns: {list(df.columns)}")
    logger.info("Column 'close' validated")
    return df
