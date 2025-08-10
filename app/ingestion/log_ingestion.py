import os
import yaml
import datetime
from loguru import logger
from tqdm import tqdm
from utils.vector_store import store_vectors, clear_old_vectors
from utils.log_utils import parse_logs, deduplicate_logs, chunk_logs
from dotenv import load_dotenv

load_dotenv()

CONFIG_PATH = "./config.yaml"

with open(CONFIG_PATH) as f:
    config = yaml.safe_load(f)

log_dir = config['log_directory']
window_days = config['embedding_window_days']

if __name__ == '__main__':
    logger.info("Starting log ingestion...")
    logs = parse_logs(log_dir)
    logs = deduplicate_logs(logs)
    logs = [log for log in logs if (datetime.datetime.now() - log['timestamp']).days <= window_days]
    chunks = chunk_logs(logs)
    store_vectors(chunks)
    logger.info("Log ingestion complete.")
