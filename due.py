"""python3 due.py [minutes_ahead]  -> items of schedule.json that should be published now (times are UTC+3)"""
import json, sys, datetime as D
tz = D.timezone(D.timedelta(hours=3)); now = D.datetime.now(tz)
ahead = D.timedelta(minutes=int(sys.argv[1]) if len(sys.argv) > 1 else 20)
j = json.load(open('schedule.json', encoding='utf-8')); out = []
for i in j['items']:
    at = D.datetime.fromisoformat(i['at']); old = D.timedelta(hours=10 if i['type'] == 'story' else 36)
    if not i.get('done') and now - old <= at <= now + ahead: out.append({**i, 'media': [j['base'] + m for m in i['media']], **({'cover': j['base'] + i['cover']} if 'cover' in i else {})})
print('now', now.isoformat(timespec='minutes'), '| due', len(out)); print(json.dumps(out, ensure_ascii=False, indent=1))
