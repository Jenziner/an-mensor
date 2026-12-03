# ans – ActaNova-Spezifikation

Toolkit für KI-gestützte Erstellung der ActaNova-Spezifikation aus einer abgenommenen Use-Case-Doku. Ein Perplexity-Space (oder ein anderes KI-Tool) liest dieses Repo und führt einen Business Analyst im Chat durch die Entscheidungen. Das Ergebnis landet per Pull Request im Projekt-Repo.

Teil der Kette: **ucg** (fachliche Use-Case-Doku) → **ans** (ActaNova-Spezifikation) → **and** (ActaNova-GeKonf Development, Transportdateien).

## Inhalt

| Datei | Zweck |
|---|---|
| `system-prompt.md` | Text für das Instructions-Feld des Spaces |
| `playbook.md` | Verbindliches Regelwerk (Denkmodell, Runden, Entscheidungsprotokoll) |
| `templates/` | Vorlagen: Kontext, Status, Entscheidung, Rückfragen, `typen.yaml`, Start-Prompt, Action |
| `tools/ans_check.py` | Deterministischer Check der Spezifikation (wird ins Projekt-Repo kopiert) |
| `CHANGELOG.md` | Änderungen je Version |

## Space einrichten

1. Neuen Space anlegen und den GitHub-Connector aktivieren.
2. Inhalt von `system-prompt.md` (ab «ROLLE») ins Instructions-Feld kopieren. Der Prompt verweist auf die gepinnte Version dieses Repos.
3. Neuen Chat mit «Hallo» starten. Der Chat fragt nach Profil und Konfigurationskontext.

Fallback ohne Zugriff auf dieses Repo: `playbook.md` und den Ordner `templates/` herunterladen und im Chat als Anhänge hochladen.

## Versionierung

Semantic Versioning (`vMAJOR.MINOR.PATCH`), Tag und GitHub Release je Version, Notizen aus `CHANGELOG.md`. `main` wird nur per Pull Request geändert. Der System-Prompt verweist auf einen Tag.

## Offen

- Lizenz festlegen.
- Spezifikationsformate für Fachdaten, Fachdatenobjekte (Register) und Prozesse folgen in späteren Durchstüchen.
