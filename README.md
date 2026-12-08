# an-mensor – ActaNova-Spezifikation

Mensor ist der Spezifikations-Agent des ActaNova-Pfads der Methode [BRASSON](https://github.com/Jenziner/brasson). Toolkit für KI-gestützte Erstellung der ActaNova-Spezifikation aus einer abgenommenen Use-Case-Doku. Ein Space bzw. Projekt (Perplexity, ChatGPT, Claude) liest dieses Repo und führt einen Business Analyst im Chat durch die Entscheidungen. Das Ergebnis landet per Pull Request im Projekt-Repo.

Teil der Kette: **Scriba** (`scriba`, technologieneutrale Use-Case-Doku) → Plattform-Entscheid → **Mensor** (`an-mensor`, ActaNova-Spezifikation) → **Machinator** (`an-machinator`, Transportdateien einer GeKonf).

## Inhalt

| Datei | Zweck |
|---|---|
| `system-prompt.md` | Text für das Instructions-Feld des Spaces |
| `playbook.md` | Verbindliches Regelwerk (Denkmodell, Runden, Entscheidungsprotokoll) |
| `templates/` | Vorlagen: Kontext, Status, Entscheidung, Rückfragen, `typen.yaml`, Start-Prompt, Action |
| `tools/mensor_check.py` | Deterministischer Check der Spezifikation (wird ins Projekt-Repo kopiert) |
| `CHANGELOG.md` | Änderungen je Version |

## Struktur des Projekt-Repos

```
.github/workflows/   Actions (mensor-check, build-transport)
docs/                UC-Doku (scriba)
spec/                ActaNova-Spezifikation (an-mensor)
code/                Transportdateien und Import-Log (an-machinator)
tools/               Skripte (mensor_check.py aus an-mensor; build_transport.py, fachdaten.py, vorlagen.py und schema/ aus an-machinator)
README.md
```

## Space einrichten

1. Neuen Space anlegen und den GitHub-Connector aktivieren.
2. Inhalt von `system-prompt.md` (ab «ROLLE») ins Instructions-Feld kopieren. Der Prompt verweist auf die gepinnte Version dieses Repos.
3. Neuen Chat mit «Hallo» starten. Der Chat fragt nach Profil und Konfigurationskontext.

Fallback ohne Zugriff auf dieses Repo: `playbook.md` und den Ordner `templates/` herunterladen und im Chat als Anhänge hochladen.

## Versionierung

Semantic Versioning (`vMAJOR.MINOR.PATCH`), Tag und GitHub Release je Version, Notizen aus `CHANGELOG.md`. `main` wird nur per Pull Request geändert. Der System-Prompt verweist auf einen Tag.

## Abgedeckt (v2.6.0)

- Dossiertypen, Geschäftsarten und ihre Zuordnungen
- Ordnungsposition als Aktivierung der GeKonf
- Gruppen und Prozesse (Eingang, Verarbeitung, Ausgang; Standard- und freie Aktivität, Benachrichtigung, Parallelität, Auswahl)
- Registerkarten, Fachdaten-Kataloge und Fachdaten (13 Datentypen)
- Stammdaten-Typen: Fachdatenobjekttypen, Aggregatsklassen, Verknüpfungsarten
- Komponentenkonfiguration und Geschäftsobjektvorlagen

## Noch nicht abgedeckt

- Geschäftsobjekte: Eingänge, Ausgänge, Dokumente, weitere Stammdaten (Personen, Organisationen)
- Prozesse: Befehlsaktivitäten (nur `SetRecipient` ist berücksichtigt, der Rest nicht beschrieben), Schlaufen
- Fachdaten: Aktivierungsbedingungen, Validierungsregeln, Dokumentfelder, korrekte Ausdrücke bei berechneten Fachdaten
- Aufbewahrung, Eingangstypzuordnung, Geschäftsvorfall- und Ordnervorlagen, mandantenfähige Komponentenkonfiguration
- Allgemein: SEDEX, Organisationsverteiler, Expertensuchen

Der Agent fragt zu einigen Punkten Fragmente ab, die Umsetzung ist aber noch nicht tragfähig. Details: BRASSON-Anleitung, Kapitel «Versionen und Grenzen». Jede Erweiterung wird aus einem echten Beispielexport abgeleitet und mit einem Import getestet.

## Offen

- Lizenz festlegen.
