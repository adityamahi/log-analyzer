import git
import os
from giturlparse import parse

REPO_LIST = [
    {"name": "repo1", "path": "./repos/repo1"},
    {"name": "repo2", "path": "./repos/repo2"},
    {"name": "repo3", "path": "./repos/repo3"},
]

def scan_repositories(error_line):
    fixes = []
    for repo in REPO_LIST:
        repo_path = repo['path']
        for root, _, files in os.walk(repo_path):
            for file in files:
                if file.endswith(".java"):
                    with open(os.path.join(root, file)) as f:
                        for line in f:
                            if error_line in line:
                                fixes.append({
                                    "repo": repo['name'],
                                    "file": file,
                                    "line": line.strip()
                                })
    return fixes