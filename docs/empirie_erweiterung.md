# Erweiterung des empirischen Teils (ENTSO-E)

Stand 20.11.2026. Alle Zahlen stammen aus `analysis.py` (`results/summary.txt`) und
`availability.py` (`results/availability.txt`). Abbildung zur Prüfung:
`figures/check_robustness_country.png`.

## Kurzfassung

- **Die Hauptaussagen sind robust.** Über 18 Ereignisdefinitionen (Fenster 1/3/7 Tage,
  80./90./95. Perzentil, jährliche oder feste trendbereinigte Schwelle) deckt
  Speicher- und Pumpspeicherwasserkraft **15–19 %** der zusätzlichen Residuallast. Der
  Zusammenhang mit dem Speicherstand bleibt deutlich (Spearman **ρ = 0,56–0,80**, alle
  p ≤ 0,001).
- **Der Effekt trägt auf Länder- und Regionsebene.** Bei gleicher europäischer
  Residuallast liefern alle acht Länder weniger Wasserkraft, wenn ihr eigener Speicher
  unter normal ist. Das 90-%-Intervall schließt null in sechs von acht Ländern und in
  allen drei Regionen aus (Ausnahme: SE, CH). Relativ am stärksten in Iberien (−56 % des
  mittleren Winterwerts), absolut am stärksten im Norden (−1,8 GW).
- **Winter 2025/26** lässt sich ergänzen, ist aber wegen einer Lücke Irlands im Februar
  2026 unvollständig. Es kommt ein langes Ereignis hinzu (ab 4.1.2026, bei
  überdurchschnittlichem Speicher). Die Kennzahlen ändern sich kaum (Anteil 17,0 %,
  ρ = 0,68). **GB und HR** kommen nicht hinzu.
- **Verfügbarkeit vs. Einsatz:** Außerhalb Norwegens bleibt die Erzeugung an
  Ereignistagen weit unter der installierten Leistung. Die Turbinenleistung begrenzt also
  nicht. Bei niedrigem Speicher ist der Preisabstand zu Deutschland bei gleicher
  Residuallast höher. Das spricht dafür, dass der Wasserwert steigt: Betreiber halten
  knappes Wasser zurück. Die Hydrologie wirkt also über eine ökonomische Entscheidung.
  Physische Nichtverfügbarkeit lässt sich mit ENTSO-E-Daten nicht direkt messen.
- **Datenbasis neu und reproduzierbar:** Die Rohdaten liegen auf dem Institutslaufwerk
  (siehe unten). Mit ihnen ergeben sich dieselben 33 Ereignisse. Der Anteil an der
  zusätzlichen Residuallast sinkt von 16,4 % auf **16,2 %**, weil Dezember 2025 jetzt
  enthalten ist. ρ bleibt 0,71, beruht aber auf **n = 32** statt 33: Das erste Ereignis
  (Januar 2015) liegt vor Beginn der Speicherreihe. README ist angepasst.

**Empfehlung:** Für das Paper die Robustheitstabelle (Paket 2) als Supplement aufnehmen
und im Methodenteil auf die Kritik von Kittel & Schill (2024) antworten. Die
Länderauswertung (Paket 3) als zweiten empirischen Befund nutzen: Der Effekt ist kein
Artefakt der Europasumme. Die Preis- und Auslastungsprüfung (Paket 5) gehört in die
Diskussion der wichtigsten Einschränkung. Den Hauptzeitraum bei 2015–2025 lassen und
Winter 2025/26 erst aufnehmen, wenn die Irland-Lücke durch einen neuen
File-Library-Download geschlossen ist.

## Paket 1: Rohdaten

- **Gefunden:** monatliche File-Library-Dateien (Format r3, Download vom 4.6.2026) unter
  `P:\Data\ENTSOE\ftp_server\Raw\` (= `\\iipsrv-file1.iip.kit.edu\synergie\Data\ENTSOE\ftp_server\Raw\`):
  `AggregatedGenerationPerType_16.1.B_C_r3` und `ActualTotalLoad_6.1.A_r3` (bis Juni 2026),
  `InstalledGenerationCapacityAggregated_14.1.A_r3`, `EnergyPrices_12.1` (bis 21.11.2025),
  `UnavailabilityOfProductionAndGenerationUnits_15.1.A_B_C_D_r3`.
- **Speicherfüllstand (16.1.D):** Die Rohdateien des ersten Laufs sind nicht mehr
  auffindbar. Gefunden habe ich nur die aufbereitete Datei `entsoe_reservoir.csv`
  (2015 bis KW 15/2026) samt `entsoe_hourly.csv.gz` (bis November 2025) in einem alten
  Arbeitsordner (`…\scratch-workspaces\…\scratch-2026-10-22-267bfa\energy-drought-hydro\data`).
  Die Speicherdatei wird unverändert weiterverwendet. Auf dem LSDF liegen
  API-Abzüge der Füllstände nur bis 2024
  (`\\os.lsdf.kit.edu\iip-projects\energy\climateData\hydro\entsoe_reservoir_filling`).
- **Neu aufbereitet:** `prepare_entsoe.py` liest jetzt bis Mai 2026. Die Rohordner sind
  als symbolische Links unter `data/raw/` eingebunden (gitignored). Liegt der Speicherordner
  nicht vor, bleibt `data/entsoe_reservoir.csv` unverändert.
- **Abgleich alt/neu (2015–2025):** gleiche 33 Ereignisse mit gleichen Start- und
  Enddaten; Anteil 16,4 % → 16,2 %; zusätzliche Wasserkraft 8,2 → 8,1 GW; ρ unverändert
  0,71. Gültige Tage 3.888 → 3.917, weil der alte Datensatz Ende November 2025 endete.

## Paket 2: Robustheit der Ereignisdefinition

`results/robustness_events.csv`. Fester Teil der Methode in allen Varianten: Pooling
≤ 2 Tage, Mindestdauer 3 Tage, Vergleich mit den übrigen Tagen Oktober–März.
„Fest, trendbereinigt“ heißt: Die geglättete Residuallast wird linear trendbereinigt,
dann gilt ein Perzentil über den ganzen Zeitraum. Das entspricht einer linear fallenden
Schwelle.

| Schwelle | Fenster | Perzentil | Ereignisse | Ereignistage | Anteil Wasserkraft an zusätzlicher RL | ρ Speicher vs. Anteil |
|---|---|---|---|---|---|---|
| jährlich | 1 d | 80 | 75 | 911 | 16,6 % | 0,56 |
| jährlich | 1 d | 90 | 56 | 412 | 15,6 % | 0,71 |
| jährlich | 1 d | 95 | 29 | 181 | 18,7 % | 0,69 |
| jährlich | 3 d | 80 | 80 | 786 | 16,9 % | 0,64 |
| jährlich | 3 d | 90 | 60 | 372 | 16,0 % | 0,73 |
| jährlich | 3 d | 95 | 32 | 164 | 18,7 % | 0,64 |
| jährlich | 7 d | 80 | 47 | 790 | 15,8 % | 0,68 |
| **jährlich** | **7 d** | **90** | **33** | **392** | **16,2 %** | **0,71** |
| jährlich | 7 d | 95 | 23 | 195 | 18,0 % | 0,66 |
| fest, trendber. | 1 d | 80 | 67 | 897 | 15,7 % | 0,64 |
| fest, trendber. | 1 d | 90 | 50 | 441 | 16,7 % | 0,80 |
| fest, trendber. | 1 d | 95 | 32 | 194 | 18,9 % | 0,71 |
| fest, trendber. | 3 d | 80 | 74 | 785 | 15,9 % | 0,68 |
| fest, trendber. | 3 d | 90 | 55 | 396 | 17,9 % | 0,77 |
| fest, trendber. | 3 d | 95 | 32 | 168 | 18,5 % | 0,60 |
| fest, trendber. | 7 d | 80 | 38 | 787 | 15,0 % | 0,71 |
| fest, trendber. | 7 d | 90 | 30 | 389 | 17,7 % | 0,77 |
| fest, trendber. | 7 d | 95 | 23 | 194 | 17,8 % | 0,75 |

Befunde:
- Der Anteil steigt leicht mit strengerer Schwelle (80. → 95. Perzentil: etwa 16 → 18–19 %).
  In seltenen, extremen Ereignissen trägt Wasserkraft also eher mehr.
- Die feste trendbereinigte Schwelle verteilt die Ereignisse ebenfalls über alle Winter
  (10–12 von 12 Wintern mit Ereignissen). Die jährliche Schwelle erzwingt also nicht
  künstlich Ereignisse in Jahren ohne echte Anspannung. Fast alle Ereignisse beginnen
  zwischen Oktober und März (≥ 98,5 %).
- Die p-Werte nutzen die Fisher-z-Näherung und setzen unabhängige Ereignisse voraus.
  Innerhalb eines Winters sind Ereignisse aber nicht unabhängig. Die p-Werte sind daher
  nur ein grober Hinweis. Die Spannweite von ρ über die Varianten ist die
  aussagekräftigere Größe.

## Paket 3: Länderebene

`results/country_hydro.csv` (eine Zeile je Land/Region), `results/country_events.csv`
(je Ereignis und Land). Wasserkraft = Speicher + Pumpspeicher-Erzeugung (brutto) des
Landes. Speicheranomalie = eigener Füllstand des Landes bzw. der Region gegenüber dem
Mittel 2015–2025 derselben Kalenderwoche. Regionen: Nordic = NO+SE (Speicher NO+SE+FI),
Alpine = AT+CH+FR+IT+SI, Iberia = ES+PT. Ereignisse sind immer die europäischen
Ereignisse.

| Einheit | Mehr Wasserkraft an Ereignistagen | Anteil an zusätzlicher EU-RL | ρ eigener Speicher vs. Beitrag | Gleiche EU-RL, Speicher unter minus über normal (90-%-Intervall) | relativ zum Wintermittel |
|---|---|---|---|---|---|
| NO | +3,4 GW | 6,8 % | 0,51 | −0,94 GW (−1,55 … −0,14) | −6 % |
| SE | +1,0 GW | 2,0 % | 0,44 | −0,68 GW (−1,45 … +0,04) | −8 % |
| FR | +1,1 GW | 2,2 % | 0,58 | −0,73 GW (−1,02 … −0,35) | −26 % |
| CH | +0,9 GW | 1,7 % | 0,51 | −0,34 GW (−0,77 … +0,04) | −19 % |
| AT | +0,3 GW | 0,7 % | 0,31 (p = 0,09) | −0,23 GW (−0,37 … −0,13) | −24 % |
| IT | +0,1 GW | 0,3 % | 0,46 | −0,16 GW (−0,30 … −0,02) | −18 % |
| ES | +0,7 GW | 1,4 % | 0,71 | −1,66 GW (−2,05 … −1,24) | −55 % |
| PT | +0,1 GW | 0,2 % | 0,76 | −0,65 GW (−0,80 … −0,49) | −71 % |
| Nordic | +4,4 GW | 8,8 % | 0,55 | −1,80 GW (−3,07 … −0,48) | −7 % |
| Alpine | +2,4 GW | 4,8 % | 0,61 | −1,15 GW (−1,85 … −0,44) | −18 % |
| Iberia | +0,8 GW | 1,6 % | 0,77 | −2,17 GW (−2,64 … −1,65) | −56 % |
| Europa (Panel) | +8,1 GW | 16,2 % | 0,71 | −4,29 GW (−7,20 … −1,09) | −11 % |

Methode „gleiche Residuallast“: Wintertage (Oktober–März) werden in 20-GW-Klassen der
europäischen Residuallast eingeteilt. Je Klasse wird die mittlere Wasserkraft bei
Speicher unter normal mit der bei Speicher über normal verglichen (nur Klassen mit
mindestens 15 Tagen je Gruppe). Die Differenzen werden mit der Zahl der Tage gewichtet.
Das Intervall stammt aus einem Bootstrap über ganze Winter (1.000 Ziehungen, Seed 1),
weil Tage innerhalb eines Winters nicht unabhängig sind. Für Europa ergibt das −4,3 GW
und bestätigt die „3–4 GW“ aus Panel b.

Befunde:
- **Norwegen** liefert gut 40 % der zusätzlichen Wasserkraft in Ereignissen
  (3,4 von 8,1 GW). Die Alpenländer zusammen liefern 2,4 GW.
- **Der Speichereffekt trägt je Land**, in allen acht Ländern mit negativem Vorzeichen.
  Relativ ist er in Iberien sehr groß (ES −55 %, PT −71 % der mittleren Winterleistung).
  Dort sind die Speicher klein, und die Dürrejahre 2017, 2022 und 2023 sind stark. Im
  Norden ist er relativ klein (−6 bis −8 %), absolut aber der größte Einzelbeitrag.
- **Norwegen bei gleicher eigener Residuallast:** Kein Effekt (−0,08 GW, Intervall
  −0,97 … +0,96). Bei gleicher europäischer Residuallast aber −0,94 GW. Norwegen deckt also
  bei niedrigem Speicher weiter seine eigene Last und **exportiert weniger**. Der Puffer
  für Europa schrumpft über den Export. Für ES, PT, FR und die Regionen ist der Effekt
  bei gleicher eigener Residuallast ähnlich groß wie bei gleicher europäischer.
- In den meisten Ländern beginnen die Ereignisse im Mittel bei normalem oder leicht
  überdurchschnittlichem Speicher. Je Land liegen 13–20 der 32–33 Ereignisse mit Speicherwert unter normal.

## Paket 4: Zeitraum (2026, GB, HR)

`results/extension_2026.csv`. Für das unvollständige Jahr 2026 (Januar–Mai) wird die
Schwelle von 2025 verwendet: Ein Perzentil über fünf Wintermonate wäre nicht
vergleichbar (Regel `MIN_YEAR_DAYS = 300` in `analysis.py`).

| Zeitraum | Schwelle | Ereignisse | Anteil an zusätzlicher RL | ρ |
|---|---|---|---|---|
| 2015–2025 | jährlich | 33 | 16,2 % | 0,71 |
| bis Mai 2026 | jährlich (2026 = 2025) | 34 | 17,0 % | 0,68 |
| 2015–2025 | fest, trendbereinigt | 30 | 17,7 % | 0,77 |
| bis Mai 2026 | fest, trendbereinigt | 29 | 18,9 % | 0,76 |

- **Neues Ereignis 4.1.–2.2.2026** (30 Tage, mittlere RL 292 GW, Wasserkraftanteil
  16,4 %, Speicher +7,4 TWh über normal).
- **Lücke:** Irland fehlt im Februar 2026 für 569 von 672 Stunden, im November 2025 für
  215 Stunden. Weil die Methode alle 26 Länder verlangt, sind im Februar 2026 nur 4 Tage
  gültig. Ohne IE (Prüfrechnung, nicht im Code) läuft das Ereignis bis 12.2.2026
  (40 Tage, Anteil 16,6 %). 2015–2025 ohne IE ergibt 32 Ereignisse, Anteil 16,3 %,
  ρ = 0,73. Irland verändert die Ergebnisse also kaum.
- **Speicher 2026** liegt nur bis KW 15 vor. Für Ereignisse im Winter reicht das.
- **GB:** nicht ergänzbar. Vollständigkeit 2021 nur 71 %, 2022 87 %, 2023 81 %. Ab 2025
  wird GB als „UK“ gemeldet, 2025 nur 65 % vollständig, 2026 ohne Lastdaten.
- **HR:** vollständig erst ab 2019. Aufnahme hieße, 2015–2018 zu verlieren. Der Beitrag
  wäre klein (Speicher + Pumpspeicher im Mittel etwa 0,5 GW, gut 1 % der europäischen
  Summe). HR bleibt außerhalb des Panels; im Speicherindex ist es schon enthalten.

## Paket 5: Verfügbarkeit vs. Einsatz – Machbarkeit und erste Ergebnisse

Was öffentlich (ENTSO-E) vorliegt und was es leistet:

| Datensatz | Liegt lokal vor | Aussage |
|---|---|---|
| Installed Capacity per Production Type (14.1.A) | ja, P:, 2014–2029 | Auslastung der Turbinenleistung an Ereignistagen: **umgesetzt** |
| Day-ahead-Preise (12.1.D) | ja, P:, bis 21.11.2025 | Wasserwert bei niedrigem Speicher: **umgesetzt** (Preisabstand zu DE) |
| Unavailability of Production and Generation Units (15.1) | ja, P:, 4,5 GB | Technische Ausfälle einzelner Blöcke. Gründe sind fast nur „Foreseen Maintenance“, „Failure“, „Complementary Information“. In Stichproben (Januar und Dezember 2022) nennt kein Freitext Wassermangel. Für Energieknappheit ungeeignet, weil ein Block mit leerem Speicher als verfügbar gilt. Nicht umgesetzt. |
| Zuflüsse | **ENTSO-E veröffentlicht keine Zuflüsse** | Ableitbar wäre ein **impliziter Zufluss** je Land und Woche: Speicheränderung + Erzeugung (Speicher + Pumpspeicher) − Pumpenergie × Wirkungsgrad. Das geht mit vorhandenen Daten, ist aber unsicher, weil Pumpspeicher teils außerhalb der gemeldeten Speicher liegen. Modellierte Zuflüsse (TYNDP 2024) liegen auf dem LSDF (`climateData\hydro\tyndp2024_hydro_inflows`), sind aber keine Beobachtung. |

**Ergebnis 1: Auslastung** (`results/availability_check.csv`; installierte Leistung
Speicher + Pumpspeicher):

| Einheit | Leistung 2025 | Tagesmittel übrige Wintertage | Tagesmittel Ereignistage | Spitzenstunde Ereignistage (Mittel / 95. Perz.) |
|---|---|---|---|---|
| NO | 27,8 GW | 55 % | 68 % | 77 % / 91 % |
| SE | 16,4 GW | 51 % | 57 % | 67 % / 79 % |
| FR | 13,9 GW | 19 % | 27 % | 51 % / 69 % |
| CH | 12,5 GW | 14 % | 21 % | 40 % / 59 % |
| AT | 6,0 GW | 15 % | 20 % | 48 % / 69 % |
| IT | 11,8 GW | 8 % | 9 % | 23 % / 36 % |
| ES | 19,2 GW | 13 % | 16 % | 27 % / 45 % |
| PT | 5,5 GW | 20 % | 22 % | 55 % / 78 % |

Außer in Norwegen (und teils Schweden) bleibt die Leistung an Ereignistagen weit unter
der installierten Leistung, selbst in der Spitzenstunde. Die Turbinenleistung begrenzt
den Beitrag also nicht. Begrenzt wird die Energie, also Wasser und sein Wert. In
Iberien ist die Auslastung an Ereignistagen mit niedrigem Speicher deutlich geringer
(ES 11 % statt 20 %, PT 17 % statt 30 %). In NO, SE und den Alpen ist der Unterschied
klein. Einschränkung: Die Länder melden Speicher- und Pumpspeicherleistung
unterschiedlich (z. B. Spanien Pumpspeicher-Erzeugung erst ab 2022, Kapazität 2023 neu
zugeordnet). Die Werte taugen für die Größenordnung, nicht für Ländervergleiche auf den
Prozentpunkt.

**Ergebnis 2: Preise.** Zuerst der Abstand des Day-ahead-Preises zu Deutschland
(DE-AT-LU bzw. DE-LU). Dadurch fallen Brennstoff- und CO₂-Preisniveau heraus, vor allem
die Gaskrise 2022. Danach Vergleich bei gleicher europäischer Residuallast, Speicher
unter minus über normal (€/MWh, 90-%-Intervall über Winter):

| Einheit | Differenz | 90-%-Intervall |
|---|---|---|
| FR | +8,5 | +1,4 … +14,5 |
| IT (Nord) | +14,5 | +1,5 … +26,6 |
| PT | +26,0 | +10,6 … +42,0 |
| Alpine | +9,9 | +1,6 … +21,0 |
| ES | +12,7 | −13,6 … +33,1 |
| NO | +8,9 | −16,5 … +36,7 |
| SE | +14,5 | −5,8 … +38,4 |
| CH | +6,1 | −4,5 … +16,6 |
| AT | −1,9 | −6,2 … +3,5 |

In fast allen Ländern ist der Strom bei niedrigem Speicher und gleicher Residuallast
relativ zu Deutschland teurer, während die Wasserkraft weniger liefert. Das passt zu
einem höheren Wasserwert: Die Betreiber sparen Wasser, statt es in der teuren Stunde
abzugeben. Für FR, IT, PT und die Alpenregion schließt das Intervall null aus, für
NO, SE und ES nicht. AT folgt eng dem deutschen Preis (gemeinsame Zone bis 2018).

**Einordnung für das Paper:** ENTSO-E erlaubt keine Trennung von „physisch nicht
verfügbar“ und „bewusst zurückgehalten“. Die Daten zeigen aber zweierlei. Erstens ist
die Turbinenleistung nicht der Engpass. Zweitens geht weniger Wasserkraft bei niedrigem
Speicher mit höheren relativen Preisen einher. Das ist das Muster einer bewirtschafteten
Knappheit: Hydrologie wirkt über den Wasserwert auf den Einsatz. Genau diese
Entscheidung modelliert F3 (Perfect Foresight vs. myopisch). Der Satz in der
Limitations-Liste kann so geschärft werden.

## Geänderte und neue Dateien

- `prepare_entsoe.py`: Zeitraum bis Mai 2026; Speicherdatei wird nur neu geschrieben,
  wenn ihr Rohordner vorliegt.
- `analysis.py`: Ereignisdefinition parametrisiert (Fenster, Perzentil, feste
  trendbereinigte Schwelle), Robustheitsgitter, Länder/Regionen, Bootstrap über Winter,
  Erweiterung 2026, Prüfabbildung. Die Hauptauswertung ist unverändert.
- `availability.py` (neu): Auslastung und Preisabstand.
- Neue Ergebnisse: `results/robustness_events.csv`, `country_hydro.csv`,
  `country_events.csv`, `extension_2026.csv`, `availability_check.csv`,
  `availability.txt`; `figures/check_robustness_country.png`.
- Wegen der neuen Datenbasis neu gerechnet: `results/summary.txt`, `events.csv`,
  `europe_daily.csv` und alle Abbildungen. Sie ändern sich nur geringfügig; die
  Ereignisse bleiben gleich.

## Offene Punkte

1. **Winter 2025/26 vollständig machen:** neuer File-Library-Download (Last und
   Erzeugung ab November 2025, Füllstände 2026) mit dem Konto des Nutzers. Danach
   `END = "2026-05-31"` als Hauptzeitraum prüfen.
2. **Speicher-Rohdaten (16.1.D)** liegen nicht mehr vor. Für volle Reproduzierbarkeit
   sollten die Monatsdateien erneut aus der File Library geladen und auf P: abgelegt
   werden.
3. **Meldebrüche:** Spanien meldet Pumpspeicher-Erzeugung erst ab 2022. Ohne sie ändern
   sich die Hauptzahlen kaum (Anteil 16,1 % statt 16,2 %, ρ 0,70 statt 0,71,
   Speichereffekt −4,15 statt −4,29 GW). Das sollte im Supplement stehen.
4. **Impliziter Zufluss** je Land als möglicher nächster Schritt (siehe Paket 5), z. B.
   als Brücke zu F1.
5. Die Zahl **n = 33** für ρ in älteren Texten auf **n = 32** korrigieren.
