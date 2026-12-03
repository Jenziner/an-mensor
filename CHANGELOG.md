# Changelog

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
