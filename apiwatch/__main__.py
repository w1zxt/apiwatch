import argparse,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from .probe import probe
from .store import record

def main():
    p=argparse.ArgumentParser()
    p.add_argument('config',type=Path)
    p.add_argument('--db',default='checks.db')
    a=p.parse_args()
    try:
        configs=json.loads(a.config.read_text())
        if not isinstance(configs,list) or not 1<=len(configs)<=100:
            raise ValueError('Configure 1–100 endpoints')
        with ThreadPoolExecutor(max_workers=8) as pool:
            results=list(pool.map(probe,configs))
        record(a.db,results)
        print(json.dumps(results,indent=2,ensure_ascii=True))
        return int(not all(r['ok'] for r in results))
    except (ValueError,OSError,KeyError,TypeError) as e:
        p.exit(2,str(e)+'\n')
if __name__=='__main__': raise SystemExit(main())
