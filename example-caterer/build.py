from pathlib import Path
import json, zipfile, re
root=Path('Inbox')
sources={}
for p in root.glob('*.zip'):
 for c in json.loads(zipfile.ZipFile(p).read('conversations.json')):
  title=c.get('title',c.get('name'))
  if title=='My knee': continue
  if 'mapping' in c:
   lines=[m['author']['role']+' · '+m['content']['parts'][0] for x in c['mapping'].values() if (m:=x['message'])]
  else: lines=[m['sender']+' · '+m['text'] for m in c['chat_messages']]
  sources[title]=(p.name+' / '+title,'\n'.join(lines))
def note(key,pattern,indices):
 p=next(root.glob(pattern))
 lines=p.read_text().splitlines()
 sources[key]=(p.name,'\n'.join(lines[i] for i in indices))
for k,idx in [('oven',[4,5]),('gas',[10]),('amit',[0,1,2,6,7]),('cohen',[8,9])]: note(k,'Whats*',idx)
for k,pattern,idx in [('linen','mail*',[2,7]),('levi','levi*',[0]),('staff','staff*',[0]),('ideas','ideas*',[0,1]),('pack','how*',[0]),('old','prices*',range(4))]:note(k,pattern,idx)
data=[]
def ticket(cat,title,summary,*refs):
 data.append(dict(tags=cat.split('/'),title=title,body=summary,refs=[sources[k] for k in refs]))
ticket('Today/Open questions','Check oven 2','Tom reported another tripped fuse on 9 Dec. The team agreed to use only oven 1. The electrician was booked for 29 Dec at 09:00. Confirm the outcome before using oven 2.','oven')
ticket('Today/Guests/Open questions','Cohen · check payment','1,840 outstanding since 3 Dec as of the 18 Dec note. Cohen reported no invoice on 21 Dec. Noa planned to resend it on 22 Dec. Check delivery and payment.','Invoice text','cohen')
ticket('Today/Projects/Guests/Open questions','Orion · put lunch in writing','Verbal yes for 30 guests every Thursday starting in January. Confirm the first date, menu, price and notice period in writing.','Company lunch for Orion')
ticket('Today/Projects/Guests','Levi tasting','3 Jan 2027 · 18:00 · Our kitchen · 6 guests. The bride does not eat mushrooms. Tom counted six gas cans on 27 Dec. Check supplies before the tasting.','levi','gas')
ticket('Today/Projects/Guests/Decisions/Open questions','Levi wedding · verify deposit','14 Feb 2027 · 120 guests × 85 vegetarian + 900 sweet table = 11,100. The owner approved 20% once for the Amit referral. The draft suggests 2,220 due 5 Jan 2027. Confirm the date and payment status.','Offer for the Levi wedding','old')
ticket('Guests/Projects/Open questions','Amit · ask for the May date','Rina was asked to follow up on a bar mitzvah for 90 guests. The earlier birthday for 40 kept the promised rate of 79.','amit')
ticket('People/How we work/Decisions','Rina · cook','Full time since 2022. Rina always checks the allergy labels before loading the van. The chat also suggests asking ten days ahead and labelling each tray.','staff','Allergy list')
ticket('People','Tom · driver and setup','Tuesday to Saturday.','staff')
ticket('People','Noa · kitchen contact','Noa coordinated the electrician visit and the Cohen invoice follow-up.','oven','cohen')
ticket('Prices/Decisions','Vegetarian · 85 per guest','The 12 Nov 2026 decision replaces the 2025 rate of 79. The old sheet listed a minimum of 20. Verify the minimum for new quotes.','Price per person','old')
ticket('Prices/Decisions','Company stew · 62 per guest','Minimum 25 guests. Selected for the winter menu on 10 Dec 2026.','Menu for winter')
ticket('Prices','2025 price list','Oven menu 74 per guest, minimum 20. Sweet table 900 flat. Verify before quoting new events.','old')
ticket('Prices/Open questions','Nordic Linen · order deadline','Tablecloths rise from 12 to 14 each on 1 Feb 2027. Orders before 31 Jan keep 12. Confirm the rate for 31 Jan itself.','linen')
ticket('Decisions/How we work','Green Valley · delivery watch','Two late deliveries reported in December. On a third, switch to Orchard Brothers at 4% more.','Supplier is late')
ticket('Projects/Decisions','Van lease','Lease starts 1 Mar 2027.','New van')
ticket('How we work','Loading order','Cold boxes, ovens, plates, then glasses last. Keep gas cans upright.','pack')
ticket('Projects','Ideas to explore','Ask Orion about company cooking evenings. Ask Tom about his friend for website photos.','ideas')
for tag in dict.fromkeys(t for item in data for t in item['tags']):
 md='# '+tag+'\n\n[[Start]]\n'
 for item in data:
  if tag in item['tags']:
   md+='\n## '+item['title']+'\n'+item['body']+'\n\nSources — '+ ' · '.join(r[0] for r in item['refs'])+'\n\n'+' · '.join('[['+t+']]' for t in item['tags'] if t!=tag)+'\n'
 Path('Brain',tag+'.md').write_text(md)
if Path('template.html').exists(): Path('Blue Table.html').write_text(Path('template.html').read_text().replace('DATA_HERE',json.dumps(data).replace('<','\\u003c')))
