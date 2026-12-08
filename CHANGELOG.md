# Changelog

## v2.6.0

Umbenennung zu Mensor (alt `ans`).


## v2.5.0

Komponentenkonfiguration und Geschäftsobjektvorlagen (Durchstich 6).

- Neue Typen in `typen.yaml`: `komponentenkonfigurationen` (KK-) und `geschaeftsobjektvorlagen` (GV-).
- Komponentenkonfiguration: eine systemweite Konfiguration je Komponente und GeKonf, mit Konfigurationstyp-ID der Komponente und einer Liste von Eigenschaften mit Standardwerten (wie früher INI-Dateien). Sie dient dazu, Werte, die ein Skript oder eine Komponente braucht (zum Beispiel die zuständige Sektion), nicht fest im Code zu hinterlegen, sondern einstellbar zu halten. Es gibt sie nur, wenn die GeKonf sie braucht. Mandantenfähige Konfiguration und Verfügbarkeitszuordnungen sind nicht enthalten.
- Geschaeftsobjektvorlage: eine Dossiervorlage mit Name, Dossiertyp, optional Prozess (wird als zu startender Prozess vorbelegt) und zwei Initialisierungsskripten. Das Skript vor dem Erstellen der untergeordneten Objekte ist der Normalfall, mit dem Fachdaten schon vor dem Anlegen belegt werden können; das Skript danach ist selten nötig. Die Stammordnervorlage entsteht im Transport automatisch.
- Platzhalter in den Skripten: `{{fd:FD-001}}` (Bezeichner des Fachdatums), `{{kw:FK-001/Wert}}` (Bezeichner des Katalogwerts) und `{{id:VA-001}}` (TransportID, auch FDOT- und AK-). Damit stehen keine festen Bezeichner im Skript.
- Playbook: neuer Abschnitt 4g; Runde 6 (Konfiguration und Vorlagen) nach den Prozessen; Anpassungen in den Abschnitten 2, 3, 4, 4a, 8, 9, 10, 11 und 13.
- `an-mensor_check.py` prüft die neuen Typen, die Konfigurationstyp-ID, doppelte Eigenschaften, Klartextwerte bei Passwort-ähnlichen Eigenschaften, Dossiertyp und Prozess der Vorlage und die Platzhalter.
- Nicht enthalten: Geschäftsvorfallvorlage und Ordnervorlagen (brauchen Beispielexporte), andere Werte der Geschäftszeichenbildung für Subdossiers als `Numerator`.

## v2.4.0

Stammdaten: Fachdatenobjekttyp, Aggregatsklasse und Verknüpfungsart (Durchstich 5).

- Neue Typen in `typen.yaml`: `fachdatenobjekttypen` (FDOT-), `aggregatsklassen` (AK-) und `verknuepfungsarten` (VA-). Fachdatum kennt den neuen Datentyp `aggregat`; die Verwendung kann auch auf FDOT- und AK- verweisen.
- Playbook: neuer Abschnitt 4f (Fachdatenobjekte, Aggregate, Stammdatenverknüpfung). Klar getrennt sind Typ und Instanz (Instanzen werden nie spezifiziert), Fachdatenobjekt (Stammdaten, Register) und Dossier (Geschäft), Objektzeiger (präzise Auswahl, zeigt nur in eine Richtung) und Stammdatenverknüpfung (sichtbar von beiden Seiten).
- Verknüpfungsarten sind generische Rollen, nicht je Fachdatenobjekttyp. Namensschema: Rolle des Ziels aus Sicht der Quelle; die Rückrichtung ist ein zweiter Eintrag als Paar. Die genaue Verwendung steuert der Objektzeiger.
- Objektzeiger und Stammdatenverknüpfung lassen sich nicht konfigurativ koppeln. Die Spezifikation hält dies als `entwicklungsbedarf` (dynamisches Modul) fest. Eine Validierungsregel, die prüft, ob die Verknüpfung existiert, ist als Absicherung vorgesehen (Umsetzung folgt mit den Validierungsregeln).
- Fachdatenobjekttypen sind nur auf ausdrückliche Angabe als Empfänger verwendbar (externer Empfänger, zum Beispiel für den Mailversand), sonst nicht. Aggregatsklassen haben keine Registerkarten, Fachdatenobjekttypen schon. Pflicht bei Aggregaten nur, wenn ein Prozess die Liste auswertet.
- `an-mensor_check.py` prüft die neuen Typen, die Paar-Regel der Verknüpfungsart, die Verwendung an FDOT- und AK-, den Aggregat-Datentyp und den Objektzeiger auf Fachdatenobjekte. Berechnet und Aktivierungsbedingung kennen auch die Objekttypen fachdatenobjekt und aggregat.
- Nicht enthalten: Fachdatenobjekte selbst (Instanzen), Eingang, Ausgang und Dokument als Quelle der Verknüpfungsart, Validierungsregeln, Dokumentfelder.

## v2.3.0

Fachdaten (Durchstich 4).

- Neue Typen in `typen.yaml`: `registerkarten` (RK-), `fachdatenkataloge` (FK-, mit Katalogwerten) und `fachdaten` (FD-, mit Datentyp, Registerkarte und Zuordnung zu Dossiertyp oder Geschäftsart).
- Playbook: neuer Abschnitt 4e mit den Regeln für Registerkarten, Fachdaten-Kataloge und alle zwölf Datentypen (Text, URL, Uhrzeit, Ja/Nein, Ganzzahl, Festkomma, Fließkomma, Datum, Datum mit Uhrzeit, Berechnet, Katalog, Objektzeiger). Runde 4 (Fachdaten) ist ausgearbeitet.
- Regeln: mindestens eine eigene Registerkarte nach der Hauptaufgabe der GeKonf; Pflichtfelder zurückhaltend, Ausnahme Ja/Nein; Aktivierungsbedingung bevorzugt schreibgeschützt statt ausgeblendet; Validierungsregeln, Aggregate, Fachdatenobjekte und Dokumentfelder sind noch nicht Teil der Spezifikation; Bezeichner folgen `Departement_Amt_GeKonf_Typ`.
- Klare Begriffe: Fachdaten-Katalog (die Liste), Katalogwert (der Listeneintrag) und Fachdatum vom Typ Katalog (das Feld am Objekt).
- `an-mensor_check.py` prüft Registerkarten, Fachdaten-Kataloge und Fachdaten (Datentyp, Registerkarte, Katalogbezug, Berechnet, Objektzeiger, Aktivierung, Verwendung) und warnt bei Pflichtfeldern.
- Nicht enthalten: Aggregate und Aggregatsklassen, Fachdatenobjekte (nächster Teil), Validierungsregeln, Dokumentfelder.

## v2.2.0

Gruppen und Prozesse (Durchstich 3).

- Neue Typen in `typen.yaml`: `gruppen` (ID-Präfix `GR-`, GeKonf-spezifische Gruppen mit Bezeichnung und Kurzbezeichnung) und `prozesse` (ID-Präfix `PR-`, neue Prozesse samt Vorlage). Dossiertypen und Geschäftsarten verweisen mit `PR-` auf einen neuen Prozess oder weiterhin mit `PV-` auf eine bestehende Vorlage.
- Prozessaufbau in der Spezifikation: Eingang, Verarbeitung, Ausgang mit den Knoten Standardaktivität, freie Aktivität, Benachrichtigung, Befehl `SetRecipient`, Parallelität mit Zweigen und Auswahl mit Optionen.
- Empfänger-Entscheid als feste Reihenfolge der Fragen: Prozesseigentümer, federführende Organisationseinheit, GeKonf-Gruppe, Spezialfälle. Nach einem `SetRecipient` folgt immer der Prozesseigentümer ohne Gruppe.
- Pro Aktivität wird entschieden, ob eine Standardaktivität (mit Arbeitsschrittliste und Menüaktionen) oder eine freie, leere Aktivität verwendet wird. Freie Aktivitäten und Platzhalter erhalten einen sprechenden Namen nach dem Schema «Objekt Verb».
- Playbook: neue Abschnitte 4c (Gruppen) und 4d (Prozesse), Runde 5 erweitert, Namensregeln, Typische Fehler.
- `an-mensor_check.py` prüft Gruppen und Prozesse (Knotentypen, Empfänger, Befehl, Auswahl, Verweise).
- Nicht enthalten: Fachdaten (folgen), weitere Befehle als `SetRecipient`, Benutzer und Verteiler als Empfänger.

## v2.1.0

Ordnungsposition als Aktivierung der GeKonf (Durchstich 2).

- Neuer Typ in `typen.yaml`: `ordnungspositionen` (ID-Präfix `OP-`). Die Ordnungsposition selbst wird nicht verändert; der Benutzer nennt die Ziel-Position (`ziel_id`, `kuerzel`), die Spezifikation hält fest, welche Dossiertypen ihr zugeordnet werden.
- Initialwert: genau ein Dossiertyp je Position wird bei der Neuanlage vorgeschlagen. Bei nur einem Dossiertyp ist er initial; bei mehreren fragt an-mensor nach.
- Die Zuordnung ist die «Aktivierung der GeKonf». Der Konfigurator darf sie nicht transportieren; der Administrator importiert oder stellt sie von Hand ein.
- Playbook: neuer Abschnitt 4b, Runde 3 (Struktur) um die Aktivierung erweitert, Namensregel für die Zuordnung, Typische Fehler.
- `an-mensor_check.py` prüft Ordnungspositionen (Pflichtfelder, Verweise, Initialwert) und warnt bei Dossiertypen ohne Ordnungsposition.
- Nicht enthalten: Aufbewahrung (folgt mit einem Beispielexport) und Eingangstypzuordnung (spätere Version).

## v2.0.0

Strukturwechsel und Bereinigung nach dem ersten Testlauf (BAHT).

- Neue Ordnerstruktur im Projekt-Repo: `spec/` statt `docs/actanova/`, UC-Doku bleibt in `docs/`, Transportdateien in `code/`.
- Fixwerte des Transportkanals (Kanal-ID, AppVersion, AppTitle, Export-Benutzer, Kultur) gehören zu an-machinator und werden im Intake nicht mehr erfragt.
- `kontext.yaml` ohne `actanova`-Block.
- Runde 0 legt `spec/typen.yaml` mit leeren Listen an; `an-mensor_check.py` meldet eine fehlende Datei nur noch als Warnung.
- Playbook: ein Dossiertyp hat 0 bis n Geschäftsarten; im Testlauf dürfen Runden in einem PR zusammengefasst werden; Migration von der Struktur v1.x.
- `an-mensor_check.py` erwartet den Projekt-Root als Argument (`python3 tools/an-mensor_check.py .`).

## v1.0.0

Erste Version (Durchstich 1: Dossiertypen und Geschäftsarten).

- System-Prompt mit Schritt 0 (Profil und Konfigurationskontext) und Lesepflicht für dieses Repo mit gepinnter Version.
- Playbook: ActaNova-Denkmodell, iterative Runden mit Rückschleifen, Prüfschritt gegen die UC-Doku mit Rückfragen, Entscheidungsprotokoll mit Alternativen und SWOT.
- Vorlagen: `kontext.yaml`, `STATUS.md`, `ENT-XXX-thema.md`, `rueckfragen.md`, `typen.yaml`, Start-Prompt für Teil-Chats, GitHub-Action.
- `tools/an-mensor_check.py`: Prüfung von Kontext, IDs, Verweisen, Entscheidungen, SWOT und UC-Abdeckung.
