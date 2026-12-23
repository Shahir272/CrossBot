
import os
import json
import platform

# Backend directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Configuration storage
DATA_DIR = os.path.join(BASE_DIR, "data")
CONFIG_FILE = os.path.join(DATA_DIR, "config.json")

# Detect operating system
OPERATING_SYSTEM = platform.system()

# Default settings
DEFAULT_CONFIG = {
    "source_dir": None,
    "shared_dir": None,
    "sync_enabled": False
}


def load_config():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()

    try:
        with open(CONFIG_FILE, "r") as file:
            config = json.load(file)

        return {**DEFAULT_CONFIG, **config}

    except (json.JSONDecodeError, OSError):
        return DEFAULT_CONFIG.copy()


def save_config(config):
    os.makedirs(DATA_DIR, exist_ok=True)

    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)


def update_directories(source_dir, shared_dir):
    config = load_config()

    config["source_dir"] = source_dir
    config["shared_dir"] = shared_dir

    save_config(config)


def get_directories():
    config = load_config()

    return config["source_dir"], config["shared_dir"]
