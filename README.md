# Parkdaten-Generator 1.0
Separater Prototyp, keine App-Aenderung. Python 3 und fuer PBF osmium-tool erforderlich (Linux/WSL: sudo apt install osmium-tool).

1. Regionalen PBF-Extrakt herunterladen: https://download.geofabrik.de/europe/germany/bayern/schwaben.html
2. `python generate.py schwaben-latest.osm.pbf parkdaten` (Zielordner darf noch nicht existieren).
3. manifest.json auf Anzahl und fehlende Geometrien pruefen; Dateigroessen messen. Die Datei 479_102.json sollte den bekannten Knoten enthalten, sofern er im Extrakt vorhanden ist.

Alle Tags bleiben erhalten; keine Filterung nach Zugang oder Parkplatztyp. Ausgabe entspricht Overpass-Elementen mit Mittelpunkt der Bounding Box fuer Ways/Relationen. Kacheln 0.1 Grad, bei spaeterer Umkreissuche alle geschnittenen Kacheln laden. OSM-Quellenangabe und ODbL bei Veroeffentlichung beachten. Kein automatischer Upload. Test: `python generate.py test.osm test-output` (synthetische Testdatei, bekannter Knoten nach Screenshot nachgebildet; keine echten regionalen Daten).

## Version 1.1: GitHub Actions
Neues separates Repository `parkdaten-generator` anlegen. ZIP entpacken und alle Dateien inklusive `.github/workflows/parkdaten.yml` ins Repository uebernehmen (versteckte Ordner beachten). Unter Actions > Parkdaten Schwaben testen > Run workflow > Run workflow starten. Nach Abschluss Summary und Artifact `parkdaten-schwaben` ansehen. Keine automatische Wiederholung und keine Pages-Veroeffentlichung im Pilotbetrieb. Die App bleibt unveraendert. Der reale Download und die PBF-Verarbeitung werden erstmals auf GitHub getestet.
