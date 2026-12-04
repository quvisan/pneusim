# PneuSim

Pneumatik- und E-Pneumatik-Schaltpläne zeichnen und simulieren – direkt im Browser, auch auf dem iPad und ohne Internet.

**Online:** https://quvisan.github.io/pneusim/

## Funktionen

- **Pneumatik nach ISO 1219:** Druckluftquelle, Wartungseinheit, ein- und doppeltwirkende Zylinder, 3/2- und 5/2-Wegeventile (Taster, Rollenhebel, Leerrücklauf, pneumatisch, Impulsventil), UND/ODER-Ventil, Drosselrückschlagventil, Manometer
- **E-Pneumatik nach IEC 60617:** +24 V / 0 V, Taster (Schließer/Öffner), Grenztaster, Näherungsschalter, Relais, Zeitrelais, Relaiskontakte, Magnetspulen, Leuchtmelder sowie 3/2- und 5/2-Magnetventile und 5/2-Magnetimpulsventil
- **Druck:** jeder Leitungsabschnitt hat einen Druck von 0–6 bar; Drosselrückschlagventile bestimmen, wie schnell er sich auf- und abbaut (Manometer mit Zeiger, Druckluftspeicher, Schaltdruck 3 bar) – z. B. für pneumatische Zeitverzögerungen
- **Simulation:** Strompfade, Zylinderbewegung, Rollen- und Grenztaster mit Schaltmarken am Zylinder, Ausgangsstellung, Strg+Klick für mehrere Taster gleichzeitig, Kurzschluss-Erkennung
- **Wahrheitstabelle:** Eingänge (Taster) und Ausgänge (Zylinder, Leuchten, Ventile …) wählen – alle Kombinationen werden durchsimuliert, die logische Funktion wird bestimmt (z. B. `1A1 = 1S1 ∧ 1S2` → UND), Tabelle kopierbar
- **Weitere Normsymbole:** Kompressor, Schalldämpfer, Rückschlagventil, Drosselventil, Kugelhahn, Druckregelventil (einstellbar), Druckschalter, Druckluftmotor, Zylinder mit Endlagendämpfung, 2/2-Wegeventil, 3/2-Wegeventil offen; Not-Halt, abfallverzögertes Relais, Hupe, Elektromotor
- **Assistent (offline):** prüft die Schaltung, erklärt Bauteile und Begriffe, fügt Vorlagen ein (z. B. Selbsthaltung, Zeitsteuerung, UND-Schaltung)
- Bibliothek mit Reitern *Pneumatik* und *Elektrik*, Vollbild, Speichern als `.pneu.json`, Offline-Betrieb über `sw.js`

## Dateien

| Datei | Zweck |
|---|---|
| `index.html` | Die App – eine einzige Datei, läuft auch auf älteren iPads (ab iPadOS 12). Kann auch einzeln weitergegeben werden (z. B. über IServ). |
| `sw.js` | Hält die App nach dem ersten Aufruf offline verfügbar. |
| `src/PneuSim-Quelltext.html` | Lesbarer Quelltext (moderne Browser). |
| `tools/compat.py` | Erzeugt aus dem Quelltext die iPad-kompatible `index.html`. |

## Ändern und neu bauen

1. `src/PneuSim-Quelltext.html` bearbeiten (im Browser direkt testbar).
2. `python3 tools/compat.py src/PneuSim-Quelltext.html index.html` ausführen (benötigt Python 3 und [esbuild](https://esbuild.github.io/), z. B. `npm i -g esbuild`).
3. `index.html` hochladen.

## Hinweis

Vereinfachte Simulation für Schule und Übung: Der Druckauf- und -abbau ist ein einfaches Zeitkonstanten-Modell, keine echte Strömungsberechnung.
