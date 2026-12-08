#!/usr/bin/env python3
# Deterministischer Check der ActaNova-Spezifikation (an-mensor).
# Aufruf: python3 tools/an-mensor_check.py .    (Projekt-Root; erwartet spec/... und docs/use_cases/...)
import re, sys, pathlib
import yaml

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
sp = root / 'spec'
errors, warnings, infos = [], [], []
ign = sp / 'an-mensor-check-ignore.txt'
ignore = [l.strip() for l in ign.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')] if ign.exists() else []

DYN = {'Federfuehrung', 'FederfuehrungMitGruppenbeteiligung', 'FederfuehrungOhneGruppenbeteiligung', 'ProzesseigentuemerMitGruppe',
       'ProzesseigentuemerOhneGruppe', 'StelleInGruppeDesProzesseigentuemers', 'StelleInUebergeordneterGruppeDesProzesseigentuemers',
       'ZustaendigeRegistratur', 'UebergeordneteGruppeDerFederfuehrung'}
STD = {'ZumAbschluss', 'ZumVisum', 'ZumVisumAusgang', 'ZurBearbeitung', 'ZurdigitalenSignatur', 'ZurGenehmigung', 'ZurGenehmigungAusgang',
       'ZurInformation', 'ZurKenntnis', 'ZurPhysischenUnterschrift', 'ZurStellungnahmeDokumentBefundliste', 'ZurStellungnahme', 'ZurZuteilung'}
OBJ = {'dossier', 'geschaeftsvorfall', 'eingang'}
FDOBJ = OBJ | {'fachdatenobjekt', 'aggregat'}
KINDS = ('standard', 'aktivitaet', 'benachrichtigung', 'befehl', 'parallel', 'auswahl')
DATENTYPEN = {'text', 'url', 'uhrzeit', 'janein', 'ganzzahl', 'festkomma', 'fliesskomma', 'datum', 'datumzeit', 'berechnet', 'katalog', 'objektzeiger', 'aggregat'}
ERGEBNISTYPEN = {'text', 'ganzzahl', 'janein', 'festkomma', 'fliesskomma', 'datum', 'datumzeit', 'uhrzeit'}
ZEIGERTYPEN = {'benutzer', 'gruppe', 'dokument', 'fachdatenobjekt'}
VA_OBJ = {'dossier', 'geschaeftsvorfall', 'fachdatenobjekt'}


def report(level, msg):
    if any(i in msg for i in ignore):
        infos.append(msg)
    else:
        (errors if level == 'E' else warnings).append(msg)


def load(p, required=True):
    if not p.exists():
        report('E' if required else 'W', str(p) + ' fehlt')
        return {}
    return yaml.safe_load(p.read_text(encoding='utf-8')) or {}


SEG = re.compile(r'^[A-Za-z0-9]+$')
ctx = load(sp / 'kontext.yaml')
for k in ('departement', 'amt', 'gekonf', 'gekonf_name', 'scriba_repo', 'scriba_version'):
    if not ctx.get(k):
        report('E', 'kontext.yaml: ' + k + ' fehlt')
for k in ('departement', 'amt', 'gekonf'):
    if ctx.get(k) and not SEG.match(str(ctx[k])):
        report('E', 'kontext.yaml: ' + k + ' nur Buchstaben und Ziffern')

spec = load(sp / 'typen.yaml', required=False)
dts, gas, pvs = spec.get('dossiertypen') or [], spec.get('geschaeftsarten') or [], spec.get('prozessvorlagen') or []
ops, grs, prs = spec.get('ordnungspositionen') or [], spec.get('gruppen') or [], spec.get('prozesse') or []
rks, fks, fds = spec.get('registerkarten') or [], spec.get('fachdatenkataloge') or [], spec.get('fachdaten') or []
fdots, aks, vas = spec.get('fachdatenobjekttypen') or [], spec.get('aggregatsklassen') or [], spec.get('verknuepfungsarten') or []
kks, gvs = spec.get('komponentenkonfigurationen') or [], spec.get('geschaeftsobjektvorlagen') or []
ids = {}
for it in dts + gas + pvs + ops + grs + prs + rks + fks + fds + fdots + aks + vas + kks + gvs:
    if it['id'] in ids:
        report('E', it['id'] + ': ID doppelt')
    ids[it['id']] = it
for lst, pre in ((dts, 'DT-'), (gas, 'GA-'), (pvs, 'PV-'), (ops, 'OP-'), (grs, 'GR-'), (prs, 'PR-'), (rks, 'RK-'), (fks, 'FK-'), (fds, 'FD-'),
                 (fdots, 'FDOT-'), (aks, 'AK-'), (vas, 'VA-'), (kks, 'KK-'), (gvs, 'GV-')):
    for it in lst:
        if not it['id'].startswith(pre):
            report('E', it['id'] + ': ID muss mit ' + pre + ' beginnen')
seen = set()
for it in dts + gas + grs + prs + rks + fks + fds + fdots + aks + vas + kks + gvs:
    key = (it['id'].split('-')[0], it.get('typ'))
    if key in seen:
        report('E', it['id'] + ': typ ' + str(it.get('typ')) + ' doppelt')
    seen.add(key)

ucdir = root / 'docs' / 'use_cases'
ucs = set(re.findall(r'(UC-\d+)', ' '.join(p.name for p in ucdir.glob('UC-*.md')))) if ucdir.exists() else set()
ents = {}
for p in (sp / 'entscheidungen').glob('ENT-*.md') if (sp / 'entscheidungen').exists() else []:
    ents[re.match(r'(ENT-\d+)', p.name).group(1)] = p.read_text(encoding='utf-8')


def check_entscheid(i, it):
    e = it.get('entscheid')
    if not e or e not in ents:
        report('E', i + ': entscheid fehlt oder ENT-Datei nicht vorhanden (' + str(e) + ')')
    elif not re.search(r'\*\*Status:\*\*\s*Entschieden', ents[e]):
        report('W', i + ': ' + e + ' ist noch nicht entschieden')


covered = set()
for it in dts + gas + grs + prs + rks + fks + fds + fdots + aks + vas + kks + gvs:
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
    check_entscheid(i, it)
    for g in it.get('geschaeftsarten') or []:
        if g['ref'] not in ids:
            report('E', i + ': Geschaeftsart ' + g['ref'] + ' unbekannt')
    for p in it.get('prozessvorlagen') or []:
        if p['ref'] not in ids or not p['ref'][:3] in ('PV-', 'PR-'):
            report('E', i + ': Prozessvorlage ' + p['ref'] + ' unbekannt (PV- oder PR- erwartet)')
    if it.get('prozessvorlagen') and it.get('prozessstart_erforderlich', True) is False:
        report('W', i + ': Prozess referenziert, aber Prozessstart nicht erforderlich')

for g in grs:
    if not (g.get('kurzbezeichnung') or {}).get('de'):
        report('E', g['id'] + ': kurzbezeichnung.de fehlt')

for r in rks:
    if not (r.get('registerkartenname') or {}).get('de'):
        report('E', r['id'] + ': registerkartenname.de fehlt (sichtbarer Name der Registerkarte)')
if fds and not rks and not all(all(str(u.get('ref', '')).startswith('AK') for u in (f.get('verwendung') or [])) for f in fds):
    report('E', 'Fachdaten ohne Registerkarte: mindestens eine GeKonf-Registerkarte (RK-) anlegen')

for k in fks:
    werte = k.get('werte') or []
    if not werte:
        report('W', k['id'] + ': Fachdaten-Katalog ohne Werte')
    vt = set()
    for v in werte:
        if not SEG.match(str(v.get('typ', ''))):
            report('E', k['id'] + ': Katalogwert-typ nur Buchstaben und Ziffern: ' + str(v.get('typ')))
        if v.get('typ') in vt:
            report('E', k['id'] + ': Katalogwert-typ doppelt: ' + str(v.get('typ')))
        vt.add(v.get('typ'))
        if not (v.get('name') or {}).get('de'):
            report('E', k['id'] + ' ' + str(v.get('typ')) + ': name.de fehlt')

for o in fdots:
    if o.get('empfaenger') and not o.get('empfaenger_grund'):
        report('W', o['id'] + ': als Empfaenger verwendbar nur mit Begruendung (empfaenger_grund): das Objekt muss den Charakter eines externen Empfaengers haben')

for v in vas:
    i = v['id']
    q, z = v.get('quelle'), v.get('ziel')
    if q not in VA_OBJ or z not in VA_OBJ:
        report('E', i + ': quelle und ziel muessen dossier, geschaeftsvorfall oder fachdatenobjekt sein')
    elif (q == 'fachdatenobjekt') == (z == 'fachdatenobjekt'):
        report('E', i + ': nur dossier oder geschaeftsvorfall <-> fachdatenobjekt wird unterstuetzt')
    g = v.get('gegenueber')
    if g:
        o = ids.get(g)
        if not o or not str(g).startswith('VA-'):
            report('E', i + ': gegenueber ' + str(g) + ' unbekannt (VA-)')
        elif o.get('gegenueber') != i or o.get('quelle') != z or o.get('ziel') != q:
            report('E', i + ': gegenueber ' + g + ' muss zurueckverweisen und Quelle und Ziel vertauschen')
    elif q != z:
        report('W', i + ': Verknuepfungsart ohne Gegenueber; die Rueckrichtung heisst dann gleich (nur sinnvoll bei neutraler Rolle)')

for f in fds:
    i = f['id']
    dt = f.get('datentyp')
    if dt not in DATENTYPEN:
        report('E', i + ': datentyp ' + str(dt) + ' unbekannt')
        continue
    use = f.get('verwendung') or []
    only_agg = bool(use) and all(str(u.get('ref', '')).startswith('AK') for u in use)
    if not only_agg and (f.get('registerkarte') not in ids or not str(f.get('registerkarte')).startswith('RK-')):
        report('E', i + ': registerkarte fehlt oder unbekannt (RK-)')
    if f.get('erforderlich') and dt == 'aggregat':
        report('W', i + ': Aggregat als Pflichtfeld verlangt mindestens einen Eintrag; nur setzen, wenn ein Prozess die Liste auswertet (technische Erfordernis)')
    elif f.get('erforderlich') and dt != 'janein':
        report('W', i + ': Pflichtfeld nur setzen, wenn technisch zwingend (Berechnung, Prozessentscheid); es blockiert das Speichern')
    if dt == 'janein' and f.get('erforderlich') is False:
        report('W', i + ': Ja/Nein ohne Pflicht erlaubt den Zustand Unbestimmt; Normalfall ist erforderlich')
    if dt == 'katalog':
        k = ids.get(f.get('katalog'))
        if not k or not str(f.get('katalog')).startswith('FK-'):
            report('E', i + ': katalog fehlt oder unbekannt (FK-)')
        elif f.get('initialwert') is not None and f['initialwert'] not in [v.get('typ') for v in k.get('werte') or []]:
            report('E', i + ': initialwert ' + str(f['initialwert']) + ' ist kein Wert des Katalogs')
    if dt == 'berechnet':
        if f.get('objekttyp') not in FDOBJ:
            report('E', i + ': objekttyp muss dossier, geschaeftsvorfall, eingang, fachdatenobjekt oder aggregat sein')
        if f.get('ergebnistyp') not in ERGEBNISTYPEN:
            report('E', i + ': ergebnistyp ' + str(f.get('ergebnistyp')) + ' unbekannt')
        if not f.get('ausdruck'):
            report('E', i + ': ausdruck fehlt')
    if dt == 'objektzeiger':
        if f.get('zeigertyp') not in ZEIGERTYPEN:
            report('E', i + ': zeigertyp ' + str(f.get('zeigertyp')) + ' unbekannt')
        if f.get('zeigertyp') == 'fachdatenobjekt':
            if f.get('fdo_typ') and (f['fdo_typ'] not in ids or not str(f['fdo_typ']).startswith('FDOT-')):
                report('E', i + ': fdo_typ ' + str(f['fdo_typ']) + ' unbekannt (FDOT-)')
            vk = f.get('verknuepfung')
            if vk and (vk not in ids or not str(vk).startswith('VA-')):
                report('E', i + ': verknuepfung ' + str(vk) + ' unbekannt (VA-)')
            if not vk:
                report('W', i + ': Objektzeiger auf Fachdatenobjekt ohne Stammdatenverknuepfung; die Beziehung ist vom Stammdatenobjekt aus nicht sichtbar')
            elif not f.get('entwicklungsbedarf') and not f.get('validierung'):
                report('W', i + ': Objektzeiger und Stammdatenverknuepfung koennen nicht konfigurativ gekoppelt werden; entwicklungsbedarf (dynamisches Modul) oder validierung (Verknuepfung existiert) angeben')
    if f.get('entwicklungsbedarf'):
        report('W', i + ': Entwicklungsbedarf: ' + str(f['entwicklungsbedarf']))
    if dt == 'aggregat':
        ak = ids.get(f.get('aggregatsklasse'))
        if not ak or not str(f.get('aggregatsklasse')).startswith('AK-'):
            report('E', i + ': aggregatsklasse fehlt oder unbekannt (AK-)')
        if f.get('liste') is False:
            report('W', i + ': Aggregat ohne Liste erlaubt nur einen Eintrag und ist im GUI nicht erkennbar')
        if any(str(u.get('ref', '')).startswith('AK') for u in use):
            report('W', i + ': Aggregat in Aggregat ist nicht verifiziert')
    a = f.get('aktivierung')
    if a:
        if a.get('objekttyp') not in FDOBJ:
            report('E', i + ': aktivierung.objekttyp muss dossier, geschaeftsvorfall, eingang, fachdatenobjekt oder aggregat sein')
        if not a.get('ausdruck'):
            report('E', i + ': aktivierung braucht einen Ausdruck (wahr oder falsch)')
        if a.get('modus', 'Editable') == 'Visible':
            report('W', i + ': Aktivierungsbedingung mit Visible blendet aus; Editable (schreibgeschuetzt) bevorzugen')
    if f.get('validierung'):
        report('W', i + ': Validierungsregeln werden noch nicht umgesetzt (spaetere Ausbaustufe)')
    if not use:
        report('W', i + ': Fachdatum ohne Verwendung (keinem Typ zugeordnet)')
    for u in use:
        if u.get('ref') not in ids or str(u.get('ref'))[:3] not in ('DT-', 'GA-', 'FDO', 'AK-'):
            report('E', i + ': Verwendung ' + str(u.get('ref')) + ' unbekannt (DT-, GA-, FDOT- oder AK-)')
        elif str(u.get('ref')).startswith('AK-') and u.get('registerkarte'):
            report('W', i + ': Registerkarte bei Aggregat nicht moeglich (Listen haben keine Registerkarten)')

GUIDRE = re.compile(r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')
SECRET = re.compile(r'passw|secret|token|apikey|privatekey|kennwort', re.I)
PHRE = re.compile(r'\{\{\s*(fd|kw|id)\s*:\s*([^}]*?)\s*\}\}')


def check_placeholders(i, text):
    for kind, arg in PHRE.findall(text or ''):
        if kind == 'fd':
            if not arg.startswith('FD-') or arg not in ids:
                report('E', i + ': Platzhalter {{fd:' + arg + '}} unbekannt (FD-)')
        elif kind == 'kw':
            ref, _, wert = arg.partition('/')
            k = ids.get(ref)
            if not ref.startswith('FK-') or k is None or wert not in [v.get('typ') for v in k.get('werte') or []]:
                report('E', i + ': Platzhalter {{kw:' + arg + '}} unbekannt (FK-xxx/Wert)')
        elif not any(arg.startswith(p) for p in ('VA-', 'FDOT-', 'AK-')) or arg not in ids:
            report('E', i + ': Platzhalter {{id:' + arg + '}} unbekannt (VA-, FDOT- oder AK-)')


for k in kks:
    i = k['id']
    if not GUIDRE.match(str(k.get('konfigurationstyp_id', ''))):
        report('E', i + ': konfigurationstyp_id fehlt oder ist keine GUID (die GUID liefert die Komponente)')
    werte = k.get('werte') or []
    if not werte:
        report('W', i + ': Komponentenkonfiguration ohne Werte')
    props = set()
    for v in werte:
        p = str(v.get('eigenschaft', ''))
        if not re.match(r'^\w+$', p):
            report('E', i + ': eigenschaft fehlt oder ungueltig: ' + p)
        elif p in props:
            report('E', i + ': eigenschaft doppelt: ' + p)
        props.add(p)
        if v.get('wert') is None:
            report('E', i + ' ' + p + ': wert fehlt')
        if SECRET.search(p):
            report('W', i + ' ' + p + ': Wert steht im Klartext in Spezifikation, Repo und Excel; Geheimnisse gehoeren in den Vault, hier nur dessen Namen')

for g in gvs:
    i = g['id']
    if g.get('dossiertyp') not in ids or not str(g.get('dossiertyp')).startswith('DT-'):
        report('E', i + ': dossiertyp fehlt oder unbekannt (DT-)')
    pr = g.get('prozess')
    if pr and (pr not in ids or str(pr)[:3] not in ('PR-', 'PV-')):
        report('E', i + ': prozess ' + str(pr) + ' unbekannt (PR- oder PV-)')
    if g.get('geschaeftszeichen_subdossier', 'Numerator') != 'Numerator':
        report('W', i + ': Geschaeftszeichenbildung Subdossier ' + str(g['geschaeftszeichen_subdossier']) + ' ist nicht verifiziert (nur Numerator stammt aus einem Export)')
    for key in ('skript_vor', 'skript_nach'):
        check_placeholders(i, g.get(key))
    if not (pr or g.get('skript_vor') or g.get('skript_nach')):
        report('W', i + ': Vorlage ohne Prozess und ohne Skript hat ausser dem Namen keine Wirkung')


def check_recipient(p, e):
    if not isinstance(e, dict) or not e:
        report('E', p + ': empfaenger fehlt')
        return
    for k in e:
        if k not in ('gruppe', 'stelle', 'dynamisch'):
            report('E', p + ': empfaenger-Feld ' + k + ' nicht zulaessig (nur gruppe, stelle, dynamisch; Benutzer und Verteiler werden nicht verwendet)')
    if 'gruppe' in e and (e['gruppe'] not in ids or not str(e['gruppe']).startswith('GR-')):
        report('E', p + ': Gruppe ' + str(e['gruppe']) + ' unbekannt')
    if 'dynamisch' in e and e['dynamisch'] not in DYN:
        report('E', p + ': dynamischer Empfaenger ' + str(e['dynamisch']) + ' unbekannt')
    if 'stelle' in e and 'gruppe' not in e and 'dynamisch' not in e:
        report('E', p + ': Stelle immer mit Gruppe')
    if not any(k in e for k in ('gruppe', 'dynamisch')):
        report('E', p + ': empfaenger braucht gruppe oder dynamisch')


def check_nodes(pid, lst, path):
    after_cmd = False
    for i, n in enumerate(lst or []):
        p = pid + ' ' + path + '/' + str(i)
        kinds = [k for k in KINDS if k in n]
        if len(kinds) != 1:
            report('E', p + ': genau ein Knotentyp erwartet, gefunden ' + str(kinds))
            after_cmd = False
            continue
        k = kinds[0]
        if k == 'standard' and n['standard'] not in STD:
            report('E', p + ': Standardaktivitaet ' + str(n['standard']) + ' unbekannt')
        if k in ('standard', 'aktivitaet', 'benachrichtigung'):
            if after_cmd:
                if n.get('empfaenger'):
                    report('W', p + ': Empfaenger wird nach SetRecipient durch den Prozesseigentuemer ohne Gruppe ersetzt')
            else:
                check_recipient(p, n.get('empfaenger'))
        elif k == 'befehl':
            if n['befehl'] != 'SetRecipient':
                report('E', p + ': nur der Befehl SetRecipient wird unterstuetzt')
            if n.get('gruppe') not in ids or not str(n.get('gruppe')).startswith('GR-'):
                report('E', p + ': Befehl braucht eine bekannte Gruppe (GR-)')
        elif k == 'parallel':
            zw = n.get('zweige') or []
            if len(zw) < 2:
                report('W', p + ': Parallelitaet mit weniger als zwei Zweigen')
            for j, z in enumerate(zw):
                if not z.get('name'):
                    report('E', p + '/Z' + str(j) + ': name fehlt')
                check_nodes(pid, z.get('knoten'), path + '/' + str(i) + '/Z' + str(j))
        elif k == 'auswahl':
            if not SEG.match(str(n.get('kuerzel', ''))):
                report('E', p + ': auswahl braucht kuerzel (nur Buchstaben und Ziffern)')
            op = n.get('optionen') or []
            if len(op) < 2:
                report('E', p + ': Auswahl braucht mindestens zwei Optionen')
            for j, o in enumerate(op):
                if not o.get('name'):
                    report('E', p + '/O' + str(j) + ': name fehlt')
                check_nodes(pid, o.get('knoten'), path + '/' + str(i) + '/O' + str(j))
        if after_cmd is False and k == 'befehl' and i == len(lst) - 1:
            report('W', p + ': SetRecipient ohne Folgeaktivitaet')
        after_cmd = (k == 'befehl')


for pr in prs:
    if pr.get('aktivitaetsobjekt') not in OBJ:
        report('E', pr['id'] + ': aktivitaetsobjekt muss dossier, geschaeftsvorfall oder eingang sein')
    if not any(pr.get(k) for k in ('eingang', 'verarbeitung', 'ausgang')):
        report('W', pr['id'] + ': Prozess ohne Knoten')
    for part in ('eingang', 'verarbeitung', 'ausgang'):
        check_nodes(pr['id'], pr.get(part), part)

used = set()
for op in ops:
    i = op['id']
    if not SEG.match(str(op.get('kuerzel', ''))):
        report('E', i + ': kuerzel nur Buchstaben und Ziffern')
    if not op.get('ziel_id'):
        report('E', i + ': ziel_id (TransportID der bestehenden Ordnungsposition) fehlt')
    if not op.get('quellen'):
        report('E', i + ': quellen fehlt')
    check_entscheid(i, op)
    lst = op.get('dossiertypen') or []
    if not lst:
        report('E', i + ': keine Dossiertypen zugeordnet')
    for d in lst:
        if d['ref'] not in ids or not d['ref'].startswith('DT-'):
            report('E', i + ': Dossiertyp ' + d['ref'] + ' unbekannt')
        used.add(d['ref'])
    n_init = sum(1 for d in lst if d.get('initialwert'))
    if n_init > 1:
        report('E', i + ': mehr als ein Initialwert')
    if len(lst) > 1 and n_init == 0:
        report('W', i + ': mehrere Dossiertypen, aber kein Initialwert festgelegt (beim Benutzer nachfragen)')
if ops:
    for it in dts:
        if it['id'] not in used:
            report('W', it['id'] + ': keiner Ordnungsposition zugeordnet (GeKonf nicht benutzbar)')

for n in spec.get('nicht_abgebildet') or []:
    covered.add(n.get('uc'))
    if not n.get('grund'):
        report('E', str(n.get('uc')) + ': nicht_abgebildet ohne Grund')
if dts or gas:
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

rf = sp / 'rueckfragen.md'
if rf.exists():
    n = len(re.findall(r'\|\s*Offen\s*\|', rf.read_text(encoding='utf-8')))
    if n:
        report('W', str(n) + ' offene Rueckfragen in rueckfragen.md')

print('an-mensor-Check: ' + str(len(dts)) + ' Dossiertypen, ' + str(len(gas)) + ' Geschaeftsarten, ' + str(len(ops)) + ' Ordnungspositionen, ' + str(len(grs)) + ' Gruppen, ' + str(len(prs)) + ' Prozesse, '
      + str(len(rks)) + ' Registerkarten, ' + str(len(fks)) + ' Fachdaten-Kataloge, ' + str(len(fds)) + ' Fachdaten, ' + str(len(fdots)) + ' Fachdatenobjekttypen, '
      + str(len(aks)) + ' Aggregatsklassen, ' + str(len(vas)) + ' Verknuepfungsarten, ' + str(len(kks)) + ' Komponentenkonfigurationen, '
      + str(len(gvs)) + ' Geschaeftsobjektvorlagen, ' + str(len(ents)) + ' Entscheide')
for tag, lst in (('FEHLER', errors), ('WARNUNG', warnings), ('AKZEPTIERT', infos)):
    for m in lst:
        print('[' + tag + '] ' + m)
print('Fehler: %d, Warnungen: %d, akzeptiert: %d' % (len(errors), len(warnings), len(infos)))
sys.exit(1 if errors else 0)
