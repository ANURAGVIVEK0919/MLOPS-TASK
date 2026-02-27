import json
import logging

def write_metrics(output_path, metrics):
    logger = logging.getLogger("mlops")
    with open(output_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    logger.info(f"metrics.json written successfully to: {output_path}")
    return None

def print_metrics(metrics):
    logger = logging.getLogger("mlops")
    metrics_str = json.dumps(metrics, indent=2)
    print(metrics_str)
    logger.info("Metrics printed to stdout")
    return None
