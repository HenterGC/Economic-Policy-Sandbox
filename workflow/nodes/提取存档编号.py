
import json,re
def main(body):
    found = re.search(r'存档 (SIM-\d+)$',json.loads(body).strip())
    return {'result':'存档 '+found[1] if found else '本次未确认存档。'}
