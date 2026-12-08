# an-mensor – ActaNova-Spezifikation

Toolkit für KI-gestützte Erstellung der ActaNova-Spezifikation aus einer abgenommenen Use-Case-Doku. Ein Perplexity-Space (oder ein anderes KI-Tool) liest dieses Repo und führt einen Business Analyst im Chat durch die Entscheidungen. Das Ergebnis landet per Pull Request im Projekt-Repo.

Teil der Kette: **scriba** (fachliche Use-Case-Doku) → **an-mensor** (ActaNova-Spezifikation) → **an-machinator** (ActaNova-GeKonf Development, Transportdateien).

## Inhalt

| Datei | Zweck |
|---|---|
| `system-prompt.md` | Text für das Instructions-Feld des Spaces |
| `playbook.md` | Verbindliches Regelwerk (Denkmodell, Runden, Entscheidungsprotokoll) |
| `templates/` | Vorlagen: Kontext, Status, Entscheidung, Rückfragen, `typen.yaml`, Start-Prompt, Action |
| `tools/an-mensor_check.py` | Deterministischer Check der Spezifikation (wird ins Projekt-Repo kopiert) |
| `CHANGELOG.md` | Änderungen je Version |

## Struktur des Projekt-Repos

```
.github/workflows/   Actions (an-mensor-check, build-transport)
docs/                UC-Doku (scriba)
spec/                ActaNova-Spezifikation (an-mensor)
code/                Transportdateien und Import-Log (an-machinator)
tools/               Skripte (an-mensor_check.py, build_transport.py)
README.md
```

## Space einrichten

1. Neuen Space anlegen und den GitHub-Connector aktivieren.
2. Inhalt von `system-prompt.md` (ab «ROLLE») ins Instructions-Feld kopieren. Der Prompt verweist auf die gepinnte Version dieses Repos.
3. Neuen Chat mit «Hallo» starten. Der Chat fragt nach Profil und Konfigurationskontext.

Fallback ohne Zugriff auf dieses Repo: `playbook.md` und den Ordner `templates/` herunterladen und im Chat als Anhänge hochladen.

## Versionierung

Semantic Versioning (`vMAJOR.MINOR.PATCH`), Tag und GitHub Release je Version, Notizen aus `CHANGELOG.md`. `main` wird nur per Pull Request geändert. Der System-Prompt verweist auf einen Tag.

## Roadmap

- v2.1.0: Ordnungsposition als Aktivierung der GeKonf (Dossiertypzuordnung).
- v2.2.0: Fachdaten (Registerkarten, Kataloge, Eigenschaften, Fachdatenobjekttypen, Zuordnungen).
- v2.3.0: Prozess in einer Minimalvariante (Teilprozesse Eingang, Verarbeitung, Ausgang).
- Offen: Aufbewahrung, Eingänge (Eingangstypzuordnung), Stammdatenverknüpfung im Dossier, Komponentenkonfiguration.

Jede Erweiterung wird aus einem echten Beispielexport abgeleitet und mit einem Import getestet.

## Offen

- Lizenz festlegen.
