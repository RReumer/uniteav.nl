#!/usr/bin/env python3
"""Zet goedgekeurde blogartikelen live op uniteav.nl.

Gebruik (vanuit de map van branch 'bouw'):
    python3 publiceer.py /pad/naar/checkout-van-main

- Elk artikel in blog/*.json met "status": "goedgekeurd" krijgt status "live"
  en de datum van vandaag (Europe/Amsterdam).
- Daarna bouwt blog.py het overzicht, de artikelen en de sitemap opnieuw in de main-checkout.
- Committen en pushen doet de agent zelf (zie AGENT.md).
Print de slugs die live zijn gezet; print niets als er niets goedgekeurd is.
"""
import json, os, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HIER = Path(__file__).resolve().parent


def main(site):
    vandaag = datetime.now(ZoneInfo('Europe/Amsterdam')).strftime('%Y-%m-%d')
    live = []
    for p in sorted((HIER / 'blog').glob('*.json')):
        a = json.loads(p.read_text(encoding='utf-8'))
        if a.get('status') == 'goedgekeurd':
            a['status'] = 'live'
            a['datum'] = vandaag
            p.write_text(json.dumps(a, ensure_ascii=False, indent=1), encoding='utf-8')
            live.append(a['slug'])
    if not live:
        return
    env = dict(os.environ, UAV_SITE=str(Path(site).resolve()))
    subprocess.run([sys.executable, str(HIER / 'blog.py')], check=True, env=env, cwd=HIER, stdout=subprocess.DEVNULL)
    print('\n'.join(live))


if __name__ == '__main__':
    main(sys.argv[1])
