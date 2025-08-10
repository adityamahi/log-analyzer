import os
import json
import datetime
from hashlib import md5

def parse_logs(log_dir):
    logs = []
    for file in os.listdir(log_dir):
        if file.endswith(".log"):
            with open(os.path.join(log_dir, file), 'r') as f:
                for line in f:
                    logs.append({
                        "raw": line.strip(),
                        "timestamp": datetime.datetime.now(),
                        "hash": md5(line.strip().encode()).hexdigest()
                    })
    return logs

def deduplicate_logs(logs):
    seen = set()
    deduped = []
    for log in logs:
        if log['hash'] not in seen:
            seen.add(log['hash'])
            deduped.append(log)
    return deduped

def chunk_logs(logs, size=500):
    return [logs[i:i + size] for i in range(0, len(logs), size)]