from pathlib import Path
import json, re, html
from urllib.parse import quote
p=Path('Brain')
sources={}
for f in Path('Vault').rglob('*.md'):
 if f.stem not in ['Dad','Logins']: sources[f.stem]=f
sources['setup']=p/'setup.md'
data={}
def page(name,rows):
 out=['# '+name,'','[[Start]] · [[Prices]]' if name!='Prices' else '[[Start]] · [[Decisions]]','']
 items=data[name]=[]
 for row in rows.strip().splitlines():
  title,body,*refs=row.split('|')
  links=[]
  for ref in refs:
   path=sources[ref]
   assert path.exists()
   links.append([ref,quote(str(path))])
  items.append([title,body,links])
  out.extend(['## '+title,body,'',' · '.join(f'[{r}](../{u})' for r,u in links),''])
 (p/(name+'.md')).write_text('\n'.join(out))
page('Today','''
Grain & Co|Call Lucie today to confirm who owns the music rights. If unresolved, ask for a written extension today. The price reopens for 2027 unless signed before 31 December.|Grain & Co|2026-12-27
Northwind 02|Check the Polish subtitle order now. Maya is unavailable for the 5 January first cut. Shorten the hammer scene.|2026-12-22|Maya|Northwind Tools|2026-12-15 Northwind
Hotel Meridian|Check for payment of €3,400 excl. VAT. If still unpaid, send the reminder planned for after Christmas.|Hotel Meridian|2026-12-10
Storage|Make space and refresh the backup before shooting. Disk B has 120 GB free for a typical 400 GB shoot. Last backup noted in August.|Hard disks
Physio Baum|Prepare a quote for five short clips in the first week of January.|2026-12-10
''')
page('Customers','''
Grain & Co|Nine bakeries. Lucie sent a one-year offer on 18 December. Referred by Physio Baum.|Grain & Co|Physio Baum|2026-12-18
Northwind Tools|Hand tools, 80 people. Petra Lang commissioned three product films.|Northwind Tools
Hotel Meridian|Mr. Oduya manages the hotel. They want a winter version, date open.|Hotel Meridian
Physio Baum|May film paid. Happy with the result and requested five more clips in December.|Physio Baum|2026-12-10
''')
page('Projects','''
Grain & Co • Annual offer|One film a month from January at €1,000 per film excl. VAT. Signature requested before 31 December to keep that price.|Grain & Co
Northwind 01–03|Film 1 released. Film 2 script signed and 380 GB shot on 3 December. About one third edited on 22 December. First cut due 5 January. Film 3 moved to February.|Northwind Tools|2026-12-03|2026-12-22|2026-12-15 Northwind
Hotel Meridian • Image film|Delivered and invoiced 20 November. Invoice 2026-31 for €3,400 excl. VAT marked unpaid. On 10 December the manager said accounting had it.|Hotel Meridian|2026-11-20|2026-12-10
Physio Baum • Five clips|Offer promised for the first week of January.|2026-12-10
Ideas|Pitch “One minute with the boss” to small factories. Ask Hotel Meridian about a winter reel.|Ideas
''')
page('People','''
Lucie|Grain & Co contact for the contract and music rights question.|Grain & Co
Petra Lang|Northwind marketing. Call her for a reply. Birthday 9 January.|Petra Lang|Northwind Tools
Maya|Freelance editor, fast with subtitles. Her note lists 1–12 January as unavailable. The 22 December note says January more generally.|Maya|2026-12-22
Mr. Oduya|Hotel Meridian manager and invoice contact.|Hotel Meridian|2026-12-10
''')
page('Prices','''
Day rate • Conflicting notes|14 October sets €1,000/day excl. VAT for everyone, agreed with Northwind. The 2 March rate sheet still says €900/day excl. VAT. Use the newer decision provisionally and confirm before quoting.|2026-10-14|Northwind Tools|Rates
Editing and drone|Editing €550/day excl. VAT. Drone adds €200/day excl. VAT. Collect one third before the first shoot day.|Rates
Maya • Freelance cost|€350/day excl. VAT for editing.|Maya
Grain & Co • Offer|€1,000 per film excl. VAT, one per month for a year.|Grain & Co
Display convention|All amounts shown in euros excluding VAT per your preference. Original notes omit tax details. Verify against contracts or invoices before billing.|setup
''')
page('Decisions','''
Northwind • 15 December|Use onscreen text only, no voice. Shorten the hammer scene in film 2. Move film 3 to February.|2026-12-15 Northwind
Day rate • 14 October|The diary sets €1,000/day excl. VAT for everyone. The older sheet differs.|2026-10-14|Rates
Footage policy|Keep raw footage. Deliver only finished work.|How I shoot
Workspace • 30 December|Solo access. Dark cinematic screen with very large type and one strong accent. Show euros excluding VAT.|setup
''')
page('How I work','''
Preproduction|Start with a 20-minute audience call. Get client approval on a signed one-page script.|How I shoot
Shoot and delivery|One day, two cameras. First cut within 10 days. Include two rounds of changes and charge a day for the third. Never hand over raw footage.|How I shoot
Equipment|Two bodies and three lenses. The 50 mm is due for repair in January.|Cameras
Media|Disk A is full with 2024–25 work. Disk B holds 2026. The offsite backup was last copied in August.|Hard disks
''')
page('Open questions','''
Grain & Co|Who owns the music rights? Has Lucie confirmed, and has the contract been signed?|Grain & Co|2026-12-27
Northwind Tools|Were Polish subtitles ordered? Is Maya available after 12 January?|2026-12-22|Maya
Hotel Meridian|Has invoice 2026-31 cleared? When should the winter version be made?|Hotel Meridian|2026-12-10
Rates|Should the March sheet be updated to reflect the October decision?|Rates|2026-10-14
Drone|Keep or sell after two uses this year?|Ideas
''')
start=p/'Start.md'
if '[[Today]]' not in start.read_text(): start.write_text(start.read_text().replace('- [[Customers]]','- [[Today]]\n- [[Customers]]'))
Path('Edit Suite.html').write_text(Path('screen.tpl').read_text().replace('DATA_HERE',json.dumps(data,ensure_ascii=False).replace('<','\\u003c')))
