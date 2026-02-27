import logging

def compute_rolling_mean(df, window):
    logger = logging.getLogger("mlops")
    logger.info(f"Computing rolling mean with window={window}")
    df_copy = df.copy()
    df_copy['rolling_mean'] = df_copy['close'].rolling(window=window, min_periods=window).mean()
    logger.info(f"Rolling mean computed. First {window-1} rows are NaN")
    return df_copy

def exclude_nan_rows(df):
    logger = logging.getLogger("mlops")
    before_count = len(df)
    cleaned_df = df[df['rolling_mean'].notna()].reset_index(drop=True)
    after_count = len(cleaned_df)
    excluded = before_count - after_count
    logger.info(f"Excluded {excluded} NaN rows from signal computation")
    logger.info(f"{after_count} rows available for signal computation")
    return cleaned_df

def generate_signal(df):
    logger = logging.getLogger("mlops")
    logger.info("Generating binary signal")
    df['signal'] = (df['close'] > df['rolling_mean']).astype(int)
    count_1 = (df['signal'] == 1).sum()
    count_0 = (df['signal'] == 0).sum()
    logger.info(f"Signal generated: {count_1} rows with signal=1, {count_0} rows with signal=0")
    return df
