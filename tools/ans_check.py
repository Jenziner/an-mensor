#!/usr/bin/env python3
# Deterministischer Check der ActaNova-Spezifikation (ans).
# Aufruf: python3 tools/ans_check.py docs   (erwartet docs/actanova/... und docs/use_cases/...)
import re, sys, pathlib
import yaml

docs = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'docs')
an = docs / 'actanova'
errors, warnings, infos = [], [], []
ign = an / 'ans-check-ignore.txt'
ignore = [l.strip() for l in ign.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')] if ign.exists() else []


def report(level, msg):
    if any(i in msg for i in ignore):
        infos.append(msg)
    else:
        (errors if level == 'E' else warnings).append(msg)


def load(p):
    if not p.exists():
        report('E', str(p) + ' fehlt')
        return {}
    return yaml.safe_load(p.read_text(encoding='utf-8')) or {}


SEG = re.compile(r'^[A-Za-z0-9]+$')
ctx = load(an / 'kontext.yaml')
for k in ('departement', 'amt', 'gekonf', 'gekonf_name', 'ucg_repo', 'ucg_version'):
    if not ctx.get(k):
        report('E', 'kontext.yaml: ' + k + ' fehlt')
for k in ('departement', 'amt', 'gekonf'):
    if ctx.get(k) and not SEG.match(str(ctx[k])):
        report('E', 'kontext.yaml: ' + k + ' nur Buchstaben und Ziffern')

spec = load(an / 'spec' / 'typen.yaml')
dts, gas, pvs = spec.get('dossiertypen') or [], spec.get('geschaeftsarten') or [], spec.get('prozessvorlagen') or []
ids = {}
for it in dts + gas + pvs:
    if it['id'] in ids:
        report('E', it['id'] + ': ID doppelt')
    ids[it['id']] = it
for lst, pre in ((dts, 'DT-'), (gas, 'GA-'), (pvs, 'PV-')):
    for it in lst:
        if not it['id'].startswith(pre):
            report('E', it['id'] + ': ID muss mit ' + pre + ' beginnen')

ucs = set(re.findall(r'(UC-\d+)', ' '.join(p.name for p in (docs / 'use_cases').glob('UC-*.md')))) if (docs / 'use_cases').exists() else set()
ents = {}
for p in (an / 'entscheidungen').glob('ENT-*.md') if (an / 'entscheidungen').exists() else []:
    ents[re.match(r'(ENT-\d+)', p.name).group(1)] = p.read_text(encoding='utf-8')

covered = set()
for it in dts + gas:
    i = it['id']
    if not SEG.match(str(it.get('typ', ''))):
        report('E', i + ': typ nur Buchstaben und Ziffern')
    if not (it.get('bezeichnung') or {}).get('de'):
        report('E', i + ': bezeichnung.de fehlt')
    q = it.get('quellen') or []
    if not q:
        report('E', i + ': quellen fehlt (UC, Entity oder Requirement)')
    for x in q:
        if str(x).startswith('UC-'):
            covered.add(x)
            if ucs and x not in ucs:
                report('E', i + ': ' + x + ' existiert nicht in docs/use_cases')
    e = it.get('entscheid')
    if not e or e not in ents:
        report('E', i + ': entscheid fehlt oder ENT-Datei nicht vorhanden (' + str(e) + ')')
    elif not re.search(r'\*\*Status:\*\*\s*Entschieden', ents[e]):
        report('W', i + ': ' + e + ' ist noch nicht entschieden')
    for g in it.get('geschaeftsarten') or []:
        if g['ref'] not in ids:
            report('E', i + ': Geschaeftsart ' + g['ref'] + ' unbekannt')
    for p in it.get('prozessvorlagen') or []:
        if p['ref'] not in ids:
            report('E', i + ': Prozessvorlage ' + p['ref'] + ' unbekannt')
    if it.get('prozessvorlagen') and it.get('prozessstart_erforderlich', True) is False:
        report('W', i + ': Prozess referenziert, aber Prozessstart nicht erforderlich')

for n in spec.get('nicht_abgebildet') or []:
    covered.add(n.get('uc'))
    if not n.get('grund'):
        report('E', str(n.get('uc')) + ': nicht_abgebildet ohne Grund')
for u in sorted(ucs - covered):
    report('W', u + ': in keinem Typ als Quelle und nicht als nicht_abgebildet erfasst')

for eid, t in ents.items():
    if not re.search(r'\*\*Status:\*\*\s*(Offen|Empfohlen|Entschieden|Prüfen)', t):
        report('E', eid + ': Status fehlt')
    opts = re.findall(r'^### Option', t, re.M)
    if len(opts) < 2:
        report('E', eid + ': weniger als 2 Optionen')
    for w in ('Stärken', 'Schwächen', 'Chancen', 'Risiken'):
        if len(re.findall(w, t)) < len(opts):
            report('E', eid + ': SWOT unvollstaendig (' + w + ')')
    for h in ('## Empfehlung', '## Entscheid', '## Warum'):
        if h not in t:
            report('E', eid + ': Abschnitt ' + h + ' fehlt')

rf = an / 'rueckfragen.md'
if rf.exists():
    n = len(re.findall(r'\|\s*Offen\s*\|', rf.read_text(encoding='utf-8')))
    if n:
        report('W', str(n) + ' offene Rueckfragen in rueckfragen.md')

print('ans-Check: ' + str(len(dts)) + ' Dossiertypen, ' + str(len(gas)) + ' Geschaeftsarten, ' + str(len(ents)) + ' Entscheide')
for tag, lst in (('FEHLER', errors), ('WARNUNG', warnings), ('AKZEPTIERT', infos)):
    for m in lst:
        print('[' + tag + '] ' + m)
print('Fehler: %d, Warnungen: %d, akzeptiert: %d' % (len(errors), len(warnings), len(infos)))
sys.exit(1 if errors else 0)
