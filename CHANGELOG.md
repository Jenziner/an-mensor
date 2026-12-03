# Changelog

## v2.2.0

Gruppen und Prozesse (Durchstich 3).

- Neue Typen in `typen.yaml`: `gruppen` (ID-Präfix `GR-`, GeKonf-spezifische Gruppen mit Bezeichnung und Kurzbezeichnung) und `prozesse` (ID-Präfix `PR-`, neue Prozesse samt Vorlage). Dossiertypen und Geschäftsarten verweisen mit `PR-` auf einen neuen Prozess oder weiterhin mit `PV-` auf eine bestehende Vorlage.
- Prozessaufbau in der Spezifikation: Eingang, Verarbeitung, Ausgang mit den Knoten Standardaktivität, freie Aktivität, Benachrichtigung, Befehl `SetRecipient`, Parallelität mit Zweigen und Auswahl mit Optionen.
- Empfänger-Entscheid als feste Reihenfolge der Fragen: Prozesseigentümer, federführende Organisationseinheit, GeKonf-Gruppe, Spezialfälle. Nach einem `SetRecipient` folgt immer der Prozesseigentümer ohne Gruppe.
- Pro Aktivität wird entschieden, ob eine Standardaktivität (mit Arbeitsschrittliste und Menüaktionen) oder eine freie, leere Aktivität verwendet wird. Freie Aktivitäten und Platzhalter erhalten einen sprechenden Namen nach dem Schema «Objekt Verb».
- Playbook: neue Abschnitte 4c (Gruppen) und 4d (Prozesse), Runde 5 erweitert, Namensregeln, Typische Fehler.
- `ans_check.py` prüft Gruppen und Prozesse (Knotentypen, Empfänger, Befehl, Auswahl, Verweise).
- Nicht enthalten: Fachdaten (folgen), weitere Befehle als `SetRecipient`, Benutzer und Verteiler als Empfänger.

## v2.1.0

Ordnungsposition als Aktivierung der GeKonf (Durchstich 2).

- Neuer Typ in `typen.yaml`: `ordnungspositionen` (ID-Präfix `OP-`). Die Ordnungsposition selbst wird nicht verändert; der Benutzer nennt die Ziel-Position (`ziel_id`, `kuerzel`), die Spezifikation hält fest, welche Dossiertypen ihr zugeordnet werden.
- Initialwert: genau ein Dossiertyp je Position wird bei der Neuanlage vorgeschlagen. Bei nur einem Dossiertyp ist er initial; bei mehreren fragt ans nach.
- Die Zuordnung ist die «Aktivierung der GeKonf». Der Konfigurator darf sie nicht transportieren; der Administrator importiert oder stellt sie von Hand ein.
- Playbook: neuer Abschnitt 4b, Runde 3 (Struktur) um die Aktivierung erweitert, Namensregel für die Zuordnung, Typische Fehler.
- `ans_check.py` prüft Ordnungspositionen (Pflichtfelder, Verweise, Initialwert) und warnt bei Dossiertypen ohne Ordnungsposition.
- Nicht enthalten: Aufbewahrung (folgt mit einem Beispielexport) und Eingangstypzuordnung (spätere Version).

## v2.0.0

Strukturwechsel und Bereinigung nach dem ersten Testlauf (BAHT).

- Neue Ordnerstruktur im Projekt-Repo: `spec/` statt `docs/actanova/`, UC-Doku bleibt in `docs/`, Transportdateien in `code/`.
- Fixwerte des Transportkanals (Kanal-ID, AppVersion, AppTitle, Export-Benutzer, Kultur) gehören zu and und werden im Intake nicht mehr erfragt.
- `kontext.yaml` ohne `actanova`-Block.
- Runde 0 legt `spec/typen.yaml` mit leeren Listen an; `ans_check.py` meldet eine fehlende Datei nur noch als Warnung.
- Playbook: ein Dossiertyp hat 0 bis n Geschäftsarten; im Testlauf dürfen Runden in einem PR zusammengefasst werden; Migration von der Struktur v1.x.
- `ans_check.py` erwartet den Projekt-Root als Argument (`python3 tools/ans_check.py .`).

## v1.0.0

Erste Version (Durchstich 1: Dossiertypen und Geschäftsarten).

- System-Prompt mit Schritt 0 (Profil und Konfigurationskontext) und Lesepflicht für dieses Repo mit gepinnter Version.
- Playbook: ActaNova-Denkmodell, iterative Runden mit Rückschleifen, Prüfschritt gegen die UC-Doku mit Rückfragen, Entscheidungsprotokoll mit Alternativen und SWOT.
- Vorlagen: `kontext.yaml`, `STATUS.md`, `ENT-XXX-thema.md`, `rueckfragen.md`, `typen.yaml`, Start-Prompt für Teil-Chats, GitHub-Action.
- `tools/ans_check.py`: Prüfung von Kontext, IDs, Verweisen, Entscheidungen, SWOT und UC-Abdeckung.
