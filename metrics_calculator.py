import logging
import time

def compute_rows_processed(df):
    logger = logging.getLogger("mlops")
    row_count = len(df)
    logger.info(f"Rows processed: {row_count}")
    return row_count

def compute_signal_rate(df):
    logger = logging.getLogger("mlops")
    signal_rate = round(df['signal'].mean(), 4)
    logger.info(f"Signal rate: {signal_rate:.4f}")
    return signal_rate

def compute_latency(start_time):
    logger = logging.getLogger("mlops")
    latency = int((time.time() - start_time) * 1000)
    logger.info(f"Latency: {latency}ms")
    return latency

def build_metrics(version, rows_processed, signal_rate, latency_ms, seed):
    logger = logging.getLogger("mlops")
    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": signal_rate,
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }
    logger.info(f"Metrics built: rows_processed={rows_processed}, signal_rate={signal_rate:.4f}, latency_ms={latency_ms}")
    return metrics
