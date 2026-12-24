"""Largest difference between the batched torch account and PortfolioEnv on random actions, for the library the runs used."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import check_account, planted
from rl.bench.data import load_task_data
from rl.bench.tasks import get_task
out = {}
for tid in ("us-sectors", "us-multi-asset"):
    task = get_task(tid); d = load_task_data(task, cache_dir=os.environ["RL_PRICING_DATA"]); d = d.rows(0, d.index_of(task.validation_start)); out[tid] = check_account(d, task.transaction_cost)
    if tid == "us-sectors": out["planted"] = check_account(planted(d, 0.1, 1000, sessions=4025), 0.0005)
json.dump(out, open("theory/account.json", "w")); print(out)
