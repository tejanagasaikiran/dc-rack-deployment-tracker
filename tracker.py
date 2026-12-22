import csv, sys
from collections import Counter
from dataclasses import dataclass

@dataclass
class Rack:
    rack_id: str; site: str; status: str; owner: str; blocker: str = ""; minutes_saved: int = 0

def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [Rack(r["rack_id"], r["site"], r["status"], r["owner"], r.get("blocker",""), int(r.get("minutes_saved") or 0)) for r in csv.DictReader(f)]

def summary(racks):
    total=len(racks); done=sum(r.status=="complete" for r in racks)
    return {"total":total,"complete":done,"completion_percent":round(done*100/total,1) if total else 0,
            "by_status":dict(Counter(r.status for r in racks)),
            "blocked":[r.rack_id for r in racks if r.blocker],
            "minutes_saved":sum(r.minutes_saved for r in racks)}

if __name__=="__main__":
    if len(sys.argv)!=3 or sys.argv[1]!="summary": raise SystemExit("Usage: python3 tracker.py summary sample_racks.csv")
    print(summary(load(sys.argv[2])))
