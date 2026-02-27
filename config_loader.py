import yaml
import os
import logging

def load_config(config_path):
    logger = logging.getLogger("mlops")
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")
    logger.info(f"Config file found: {config_path}")
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
    except yaml.YAMLError:
        raise ValueError(f"Config file is not valid YAML: {config_path}")
    if config is None:
        raise ValueError(f"Config file is empty: {config_path}")
    logger.info("Config loaded successfully")
    return config

def validate_config(config):
    logger = logging.getLogger("mlops")
    required_fields = ['seed', 'window', 'version']
    for field in required_fields:
        if field not in config:
            raise ValueError(f"Missing required config field: '{field}'")
    if not isinstance(config['seed'], int):
        raise ValueError(f"Config field 'seed' must be an integer, got {type(config['seed']).__name__}")
    if not isinstance(config['window'], int):
        raise ValueError(f"Config field 'window' must be an integer, got {type(config['window']).__name__}")
    if config['window'] <= 0:
        raise ValueError(f"Config field 'window' must be a positive integer, got {config['window']}")
    if not isinstance(config['version'], str):
        raise ValueError(f"Config field 'version' must be a string, got {type(config['version']).__name__}")
    logger.info(f"Config validated: seed={config['seed']}, window={config['window']}, version={config['version']}")
    return config
