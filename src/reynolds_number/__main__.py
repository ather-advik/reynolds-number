import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Compute Reynolds number and classify laminar/transitional/turbulent using stated pipe heuristics.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
