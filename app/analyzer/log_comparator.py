from difflib import ndiff

def compare_logs(success_logs, failure_logs):
    diffs = []
    for s, f in zip(success_logs, failure_logs):
        diff = list(ndiff(s['raw'].splitlines(), f['raw'].splitlines()))
        diffs.append(diff)
    return diffs
