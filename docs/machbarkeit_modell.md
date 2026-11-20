# Machbarkeit eines Modellteils: Wasserkraft als Puffer in europäischen Energy Droughts

Stand: 20.11.2026. Nur gelesen und kleine Prüfungen gemacht; nichts gerechnet, nichts geändert.

## Kurzfassung

- **Die Werkzeuge sind da, aber nicht verbunden.**
  - Der **Detector** liefert stündliche Residuallast 1945–2026 für 33 Länder und die
    Systemjahre 2030, 2040 und 2050. Wasserkraft ist darin nicht enthalten.
  - Das **Dispatch-Modell** (`open-tyndp-research`, PyPSA) rechnet ungedeckte Last (ENS)
    stündlich je Land und bildet Speicherwasserkraft mit Zufluss, Speicher und Pumpe ab.
    Bisher bekommt aber jedes Wetterjahr dieselben Zuflüsse (TYNDP-Stichprobe WS065).
  - Die **ERA5-Zuflüsse (E9)** sind als Code fertig, aber noch nicht für alle Jahre gerechnet
    und nur vorläufig geprüft. Der Code liegt auf einem eigenen Branch, der noch nicht mit
    den aktuellen Dispatch-Fixes zusammengeführt ist.
- **Frage 2 (Speicherbedarf, Sequent Peak)** ist mit wenig Aufwand machbar: etwa 4–6
  Personentage, Rechenzeit Minuten am Laptop. Dispatch und HPC sind dafür nicht nötig.
- **Frage 1 (ab wann wird Dürre zum Versorgungsproblem)** ist machbar, wenn E9 fertig wird.
  Das sind etwa 12–18 Personentage und rund 1.000–2.500 Kernstunden auf dem HPC. Ein großer
  Teil davon ist ohnehin geplant: Der 80-Jahre-Dispatch (N3) soll mit E9-Zuflüssen laufen.
  Das größte Risiko ist inhaltlich: Im Dispatch entsteht ENS fast nur an Netzengpässen,
  europaweit gibt es in den fünf schwersten Testjahren keine Knappheit.
- **Frage 3 (Perfect Foresight gegen myopischen Betrieb)** ist am teuersten und unsichersten:
  etwa 10–15 Personentage zusätzlich, neue Methodik (rollierender Horizont mit Wasserwerten).
  Der Dispatch-Runner verbietet einen rollierenden Horizont heute ausdrücklich.
- **Empfehlung:** ein Paper „empirisch plus kleiner Modellteil“. Der Modellteil besteht aus
  Frage 2 auf Detector-Residuallast und, sobald E9 und N3 laufen, Frage 1 als Auswertung der
  80 Dispatch-Jahre mit einem kleinen Stresstest. Frage 3 nicht in dieses Paper; höchstens
  als Ausblick oder als eigenes Folgepaper.
  Wenn das Paper schnell eingereicht werden soll (vor Februar 2027), dann empirisch plus
  Frage 2. Frage 1 hängt an E9, an der Freigabe des 80-Jahre-Laufs und an der HPC-Wartung
  vom 23.11. bis 04.12.2026.

---

## 1. Was die Werkzeuge heute können

### 1.1 Empirischer Teil (dieses Repo)

- ENTSO-E 2015–2025, 26 Länder, tägliche Europasummen (`results/europe_daily.csv`),
  33 Ereignisse mit hoher Residuallast (`results/events.csv`), Speicherfüllstand von
  16 Ländern je Woche (`results/reservoir_weekly.csv`), Kennzahlen in `results/summary.txt`.
- Residuallast = Last − Wind − PV, also dieselbe Definition wie im Detector.
- Grenze laut `README.md`: beobachteter Einsatz, nicht Verfügbarkeit; nur 11 Jahre.

### 1.2 Dunkelflauten-Detector

Repo `C:\Users\js2644\Documents\dunkelflauten-detector-current` (Arbeitsstand
`df/tender-noether-zg1y91`, cff59d9; Kern in `main` 140636a laut Projektstand).

**Fertige Läufe** auf dem LSDF unter
`\\os.lsdf.kit.edu\iip-projects\energy\climateData\capacity_factors\dunkelflaute-detector\reference\era5\1945-2026\`:

- `era5__tyndp2026-ntplus2030__europe33__1945-2026__20261118`
- `era5__tyndp2026-ntplus2040__europe33__1945-2026__20261118`
- `era5__tyndp2026-ntplus2050__europe33__1945-2026__20261118`

Alle drei sind seit 20.11. fertig (`_SUCCESS.json` vorhanden). Ältere Läufe bis 2025 liegen
unter `…\1945-2025\…__20261116`.

**Ausgaben** (geprüft im 2040-Lauf, Aufbau in `docs/outputs.md`):

| Datei | Inhalt |
|---|---|
| `system_and_events/residual_load_europe_all_years_mw.parquet` | stündliche Residuallast Europa, 1945-01-01 bis 2026-11-07, 717.504 Stunden |
| `system_and_events/per_year/<Jahr>/residual_load_by_country_mw.parquet` | stündliche Residuallast je Land |
| `…/generation_by_country_technology_mw.parquet` | Erzeugung je Land; nur `pv`, `wind_onshore`, `wind_offshore` |
| `…/demand_by_country_mw.parquet`, `…/demand_components_by_country_mw.parquet` | Last und ihre Teile (Raumwärme, Warmwasser, Kühlung, Rest) |
| `system_and_events/installed_capacities_mw.csv` | TYNDP-2026-NT+-Leistungen; nur PV und Wind |
| `system_and_events/dunkelflaute_event_catalog*.csv`, `…episode_catalog.csv` | Ereignisse (90 im globalen Katalog), Dauer, mittlere Residuallast, hydrologisches Jahr |
| `regions/region_profiles_<Jahr>.nc` (Befehl `region-profiles`) | Eingang des Dispatch je Region |

**Kapazitätsszenarien:** TYNDP 2026 NT+ für 2030, 2040, 2050, fest über alle Wetterjahre.
Dazu CMIP6-Läufe (vier Klimamodelle, vier SSPs, 1950–2099), die für Frage 1–3 aber nicht
nötig sind.

**Wasserkraft:** nicht enthalten. Residuallast ist Last minus Wind und PV.
Es gibt nur experimentelle Bausteine, die im normalen Lauf nicht laufen
(`src/dunkelflaute_pipeline/hydro.py`, `scripts/stage_hydrobasins.py`,
`prepare_hydro_plants.py`, `assign_hydro_basins.py`, `run_hydro_operation.py`;
`docs/data.md:591-599`, `docs/renewable-methodology.md:230`).

### 1.3 Dispatch-Modell: welches gemeint ist

Gemeint ist das PyPSA-Modell in **`C:\Users\js2644\Documents\open-tyndp-research`**,
Branch `research/dispatch-fixes-20261109` (c878428d, nur lokal; eigenes GitLab-Repo).
Belege: Projektstand des Detector-Projekts (Abschnitt „Code und Daten“: „Dispatch:
`Documents/open-tyndp-research`“) und der Bericht zur Dispatch-Fallprüfung (siehe Quellen).

**Nicht** gemeint ist LTM aus RESUR II (`LTM_Funktionsuebersicht.md`). LTM ist ein
heuristisches Handelsmodell in Oracle. Es setzt Speicher Tag für Tag per Peak-Shaving auf der
Residuallast ein, ohne Preise und ohne Voraussicht über den Tag hinaus (§2a, §16.3). Für
mehrtägige Dunkelflauten nennt die Übersicht das selbst ein Kernproblem und empfiehlt PyPSA
(§16.6). Für dieses Paper ist LTM nicht geeignet.

**Was das Dispatch-Modell kann:**

| Punkt | Stand | Beleg |
|---|---|---|
| System | TYNDP 2026 NT+ 2040, feste Leistungen, keine Investitionen | `docs/research_reference.md:1-9` |
| Netz | 127 AC-Regionen (T7–T9), zonal mit TYNDP-NTC, 50 Zonen (T10, Hauptvariante), Kupferplatte (T11) | Dispatch-Bericht §7.7 |
| Wetter | Wind, PV und Last je Wetterjahr aus dem Detector, hydrologisches Jahr Juni–Mai | `docs/research_reference.md:288-310`, `scripts/run_research_dispatch.py` (`rotate_to_hydrological_year`) |
| ENS | Lastabwurf mit 10.000 €/MWh (Strom und H2), stündlich je Land ausgegeben | `config/config.research-dispatch.yaml:22-27`, `run_research_dispatch.py:777-828` (`index_reference_tables`) |
| LOLE | nicht als Kennzahl, aber direkt aus der stündlichen ENS je Land zählbar | wie oben |
| Wasserkraft | je Anlage Wasserbus, fester Zufluss, Überlauf, Turbine, Pumpe, Speicher; wöchentliche Füllstandsgrenzen `MIN_RES`/`MAX_RES`, Energiebudgets für NO/SE/GR | `scripts/build_research_hydro.py:397-644` |
| Zufluss | TYNDP 2026, Stichprobe WS065 (Klimaprojektion SSP245_CMR5_2039), **in jedem Wetterjahr gleich**, 550 TWh | `docs/research_reference.md` (Tabelle „Detector weather years“), E9-Planungsbericht §1 |
| Speicherzustand | zyklisch je hydrologischem Jahr (Ende = Anfang am 1. Juni). Nicht zyklisch mit Startfüllstand ist als Option da (`cyclic: false`, `initial_soc_fraction: 0.5`), braucht aber einen neuen `case.nc` | `build_research_hydro.py:524-525`, `config/config.research-grid2040-ac127-daily.yaml:112-113` |
| Foresight | Perfect Foresight über 8.760 Stunden; `rolling_horizon` wird abgelehnt, ebenso Zerschneiden des Jahres bei zyklischen Speichern | `run_research_dispatch.py:82-91`, `:485` |
| Rollierender Horizont technisch | PyPSA 1.2.4 hat `optimize_with_rolling_horizon` | `.pixi/envs/open-tyndp/Lib/site-packages/pypsa/optimization/abstract.py:492` |
| Rechenzeit je Wetterjahr | T10 17–53 min, T9 22–31 min, T7 62–68 min; bis 105 GB RAM; 16 Kerne, MOSEK 11 | Dispatch-Bericht §7.8 |

**Bisherige Ergebnisse** (fünf schwere Testjahre 1958/59, 1962/63, 1965/66, 1986/87,
1996/97, Dispatch-Bericht §7.8–7.10):

- ENS über fünf Jahre: T10 8,95 TWh, T9 4,31 TWh, Kupferplatte T11 0.
- Die ENS entsteht ganz an Engpässen im Netz. Europa als Ganzes hat in keinem der fünf Jahre
  zu wenig Leistung, am 17.1.1966 bleiben aber nur 0,7 GW frei.
- Größter ENS-Posten ist GB (mehr Raumwärme nach FES 2024, wenig Import-NTC).
- Der 80-Jahre-Lauf (N3) ist noch nicht gerechnet. Er soll erst kommen, wenn die
  Dispatch-Fixes in `main` sind und E9 entschieden ist (Projektstand, Abschnitt B4).

### 1.4 ERA5-Hydrologie E9

„E9“ ist die Entscheidung im Detector-Projekt, die Zuflüsse wetterjahrkonsistent aus
ERA5-Abfluss zu bilden (Konsolidierung vom 16.10.2026, Abschnitt 7). In der Ideendatei
(`ideen/ideas/wasserkraft-energy-droughts.md:15`) steht E9 als „geplant“.

**Methode** (Planungsbericht vom 21.10.2026, §4): ERA5-Abfluss `ro` über die
HydroBASINS-Einzugsgebiete (Level 8) der Kraftwerke summieren, mit Laufzeit nach atlite
(1 m/s) verschieben, je TYNDP-Knoten und Typ (Laufwasser, Pondage, Speicher, offener
Pumpspeicher) zu Tagesreihen zusammenfassen, linearen Trend der Jahressummen entfernen,
Verzögerung und Jahresgang gegen die TYNDP-2024-Zuflüsse 1982–2007 kalibrieren (Prüfung
2008–2017), Niveau auf das Mittel der 30 TYNDP-2026-Stichproben je Systemjahr skalieren.

**Code:** Repo-Worktree `C:\Users\js2644\Documents\open-tyndp-research-era5-hydro`,
Branch `research/era5-hydro` (auf GitLab):

- `b776001d` (21.10.): `scripts/build_research_era5_hydro.py` (Stufen `basins`, `runoff`,
  `tyndp2024`, `inflow`), `scripts/check_research_era5_hydro.py` (Vergleich mit ENTSO-E,
  Driftdiagnose), `scripts/retrieve_research_reservoir_filling.py`, und in
  `run_research_dispatch.py` die Option `--era5-hydro` (Funktion `apply_era5_hydro`).
- `7b130b8e` (23.10.): Wochenzuordnung der ENTSO-E-Füllstände.
- Der Branch zweigt bei `10935543` ab. `research/dispatch-fixes-20261109` ist 9 Commits
  weiter, und beide ändern `run_research_dispatch.py`. Vor einem Lauf müssen die Branches
  zusammengeführt werden.

**Daten** (LSDF `\\os.lsdf.kit.edu\iip-projects\energy\climateData\`):

| Was | Stand |
|---|---|
| ERA5 `ro`, `sro`, `ssro`, `tp`, `e`, `smlt`, `sf`, `sd`, `rsn` (EUR12, stündlich) | vollständig 1945–2025 (81 Jahresdateien je Variable in `reanalysis\NetCDF\era5\surface\<v>\`) |
| HydroBASINS, TYNDP-2024-Zuflüsse 1982–2017, ENTSO-E-Füllstände | vorhanden (`hydro\hydrobasins`, `hydro\tyndp2024_hydro_inflows`, `hydro\entsoe_reservoir_filling`) |
| Becken, Oberlieger, Gewichte | vorhanden (`hydro\era5_hydro\plants.csv`, `upstream.csv`, `basin_cell_weights.csv`) |
| Tägliche Beckenreihen | **nur 1945–1951 und 1982–2024** (50 Jahre) in `hydro\era5_hydro\basin_daily\<v>\`; es fehlen 1952–1981 und 2025 |
| Zuflüsse je Knoten (`era5_hydro_inflow_<Jahr>.parquet`) und Kalibriertabelle | **nicht vorhanden.** Ein vorläufiger Lauf über 1982–2024 hat sie laut E9-Sitzung erzeugt; im Ausgabeordner liegen sie heute nicht |
| ENTSO-E-Hydro 2015–2024 je Woche | vorhanden (`entsoe_hydro_weekly.csv`) |
| Driftdiagnose | vorhanden für 44 Knoten (`diagnose_trends.csv`, `diagnose\<Knoten>.csv`), aus den 50 Jahren |

**Länder:** alle TYNDP-Hydroknoten der 33 Länder (44 Knoten in der Diagnose, z. B. NO in
fünf, SE in vier, IT in sieben Zonen).

**Validierung** (vorläufig, Lauf 1982–2024, laut letztem Bericht der E9-Sitzung):

- Gegen TYNDP 2024 in den zurückgehaltenen Jahren 2008–2017: Wochenkorrelation im Median
  0,55–0,70 je Typ, Jahreskorrelation 0,6–0,7. Gut: AT, HR, SI, SE, NON1. Schwach:
  DE-Speicher, HU, BG, ES-Laufwasser, Sizilien.
- ERA5 schwankt von Jahr zu Jahr 1,2- bis 1,7-mal so stark wie TYNDP 2024, in CH extrem.
- Gegen die EIA-Jahreserzeugung je Kapazität: Korrelation meist 0,6–0,87, Norwegen nur 0,3.
- Ein eigener Abgleich mit der ENTSO-E-Erzeugung 2015–2024 ist vorbereitet, eine Auswertung
  davon habe ich nicht gefunden. Im alten Projektstand steht für Laufwasser „r 0,7–0,8 je
  Woche“, ohne Bericht dazu.

**Drift** (eigene kleine Prüfung von `diagnose_trends.csv`, 50 Jahre): Der ERA5-Abfluss fällt
in AT (−5,6 %/Jahrzehnt, p = 0,005), FR (−9,3 %), ES (−8,6 %), RO (−7,5 %) und CH (−4,8 %,
p = 0,06), während der Niederschlag dort kaum Trend hat (−0,7 bis +1,5 %/Jahrzehnt) und die
Schneeschmelze stark fällt (−7 bis −17 %). Die Wasserbilanz schließt also nicht. Das passt
zum bekannten Problem der Schneeanhäufung in ERA5-Hochlagen (Planungsbericht §5.2, §3.2).
Laut E9-Sitzung ist der Trend in FR, DE, AT, ES und PT teils echt (auch die Beobachtung
fällt), in RO, PL, BG, CZ, SK und FI ein Artefakt. Die Trendbereinigung entfernt beides.

**Entscheidungsstand:** D1 („Endlauf 1945–2025 rechnen, Anpassung der Jahresschwankung erst
nach dem Vergleich“) ist am 16.11. freigegeben, nach dem Produktionslauf. Der ist seit 20.11.
fertig. Offen sind H4 (Speicher zyklisch oder mit Startfüllstand) und ob die
Jahresschwankung an TYNDP 2024 angepasst wird.

---

## 2. Frage 1: Ab wann wird hydrologische Dürre zum Problem für die Versorgungssicherheit?

### Vorhanden

- Dispatch mit stündlicher ENS je Land (→ ENS, LOLE, Stunden mit ENS, Spitze).
- Wind, PV und Last für 81 Wetterjahre aus dem Detector.
- E9-Code für wetterjahrkonsistente Zuflüsse und die Option `--era5-hydro`.
- TYNDP 2026 hat für 2040 30 Zuflussstichproben (WS061–WS090). WS065 ist in FR und RO die
  trockenste (Planungsbericht §4, Schritt 6). Damit gibt es auch ohne E9 eine Spanne.
- Nicht zyklischer Speicher mit festem Startfüllstand ist im Case-Bau schon vorgesehen.

### Was fehlt

1. **E9 fertig rechnen:** Beckenreihen 1952–1981 und 2025, Stufe `inflow` für 2040 (und ggf.
   2030/2050), Prüfbericht gegen TYNDP 2024 und ENTSO-E.
2. **Branches zusammenführen:** `research/era5-hydro` auf `research/dispatch-fixes-20261109`.
3. **Startfüllstand:** Mit zyklischem Speicher kann ein trockenes Jahr nie mit leeren
   Speichern beginnen. Eine Dürre über mehrere Jahre (wie 2021–2022) fehlt dann ganz. Für
   die Frage „ab wann“ braucht es einen Fall mit festem Startfüllstand, z. B. aus den
   ENTSO-E-Füllständen.
4. **Ein Maß für „Dürre“:** z. B. Zuflussanomalie des hydrologischen Jahres oder der Monate
   vor dem Winter, und Speicheranomalie am 1. Oktober, je Land und für Europa.
5. **Auswertung:** ENS und LOLE gegen dieses Maß, getrennt nach Netzfällen.

### Zwei Wege

- **(a) Auswertung der 80 Jahre:** Wenn N3 ohnehin mit E9-Zuflüssen gerechnet wird, ist
  Frage 1 eine Auswertung dieser Läufe. Wind, PV, Last und Wasser kommen dann aus demselben
  Wetterjahr, also echte Gleichzeitigkeit.
- **(b) Stresstest:** 5–8 schwere Winter (aus dem Detector-Katalog) mit Zuflüssen, die
  schrittweise trockener werden (100, 90, 80, 70 % oder die trockensten E9-Jahre), und zwei
  Startfüllständen (normal, niedrig). Das zeigt eine Schwelle: ab welchem Zuflussdefizit
  ENS deutlich steigt. Der Stresstest geht auch nur mit TYNDP-Stichproben, falls E9 hängt.

### Konkrete Schritte

| Nr. | Schritt | Personentage | Rechenzeit |
|---|---|---|---|
| 1 | E9: fehlende Beckenreihen, `inflow` 2040, Prüfbericht | 3–5 | Beckenreihen ca. 1 h; Inflow Minuten |
| 2 | Branches zusammenführen, Tests | 1–2 | – |
| 3 | Case mit festem Startfüllstand bauen (zweiter `case.nc`) | 1–2 | Case-Bau ca. 1 h |
| 4 | Stresstest (b): ca. 6 Winter × 4 Zuflussstufen × 2 Startfüllstände ≈ 50 Läufe T10 | 1 | ≈ 50 × 0,5–1 h × 16 Kerne ≈ 400–800 Kernstunden |
| 5 | Optional (a): 80 Jahre T10 mit E9 (deckt sich mit N3) | 1 | ≈ 80 × 0,5–1 h × 16 Kerne ≈ 650–1.300 Kernstunden |
| 6 | Auswertung, Abbildungen, Text | 4–6 | Minuten |
| | **Summe** | **12–18** | **≈ 1.000–2.500 Kernstunden** |

Kalenderzeit: HPC-Wartung 23.11.–04.12.2026. Realistisch sind Ergebnisse frühestens Mitte
Dezember 2026.

### Risiken

- **Netz statt Wasser:** ENS entsteht im Modell fast nur an Engpässen (GB, BE). Möglich ist,
  dass eine Dürre die ENS kaum ändert, weil der Engpass woanders liegt. Das wäre auch ein
  Ergebnis („bis zu einem Defizit von X ist Wasser kein Problem“), aber schwächer.
- **E9-Qualität:** Wochenform nur mäßig, Jahresschwankung zu groß, in CH und NO schwach.
  Gerade die Alpen und Skandinavien sind für die Frage wichtig.
- **Füllstandsgrenzen:** `MIN_RES`/`MAX_RES` sind auf WS065 abgestimmt; schon mit WS077 waren
  NOM1 und NOS1 unzulässig (`docs/research_reference.md:540-560`). Sehr trockene Jahre
  können unzulässig werden und brauchen Ausnahmen.
- **ENS-Verteilung:** Die Aufteilung der ENS auf Länder ist nicht eindeutig (Projektstand,
  „Solver“). LOLE je Land daher mit Vorsicht, Europa-Summe ist robust.
- **Abhängigkeit:** N3 braucht die Freigabe des Nutzers und gehört zum Index-Paper. Frage 1
  sollte dieselben Läufe nutzen, nicht eigene.
- **Brücke zum empirischen Teil:** Empirie ist das heutige System, das Modell das System 2040.
  Die Aussage muss das klar trennen.

---

## 3. Frage 2: Wie viel Speicher braucht es bei gleichzeitiger Wind-, Solar- und Wasserknappheit?

### Vorhanden

- Stündliche Residuallast Europa und je Land für 81 Jahre und drei Systemjahre (Detector).
- Für das heutige System die ENTSO-E-Reihen 2015–2025 in diesem Repo, inklusive Wasserkraft
  und Speicherfüllstand.
- Feste Leistungen (thermisch, Kernkraft, Wasserkraft, Speicher) im Dispatch-Case 2040.
- Zuflüsse: WS065 bzw. die 30 TYNDP-Stichproben sofort, E9 später.

### Was fehlt

- Ein kleines Skript für die Sequent-Peak-Analyse. Idee: Defizit d(t) = Residuallast(t) −
  gesicherte Leistung − Wasserkraftzufluss(t). Die Sequent-Peak-Reihe ist
  K(t) = max(0, K(t−1) + d(t)), der Speicherbedarf ist ihr Maximum, die Ereignisdauer die
  Zeit von K = 0 bis zum Maximum.
- Eine Festlegung der „gesicherten Leistung“ (z. B. thermische und nukleare Leistung mal
  Verfügbarkeit, mit und ohne Importe), am besten als Schwelle variiert. So entsteht eine
  Kurve „Speicherbedarf gegen gesicherte Leistung“.
- Zuflussvarianten: normal, trocken (trockenste Stichprobe oder trockenste E9-Jahre), und
  Wasserkraft ganz weg. Der Unterschied ist der Beitrag des Wassers.

### Konkrete Schritte

| Nr. | Schritt | Personentage | Rechenzeit |
|---|---|---|---|
| 1 | Residuallast laden, Leistungen aus `case.nc` lesen | 0,5 | Minuten |
| 2 | Sequent Peak für Europa (Kupferplatte) und große Länder/Regionen, 81 Jahre, 3 Systemjahre | 1–2 | Minuten am Laptop |
| 3 | Zuflussvarianten (TYNDP-Stichproben; später E9) | 1 | Minuten |
| 4 | Gegenprobe mit ENTSO-E 2015–2025 (heutiges System, beobachtete Wasserkraft) | 1 | Minuten |
| 5 | Abbildungen und Text | 1–1,5 | – |
| | **Summe** | **4–6** | **kein HPC** |

### Risiken

- **Kupferplatte:** Europa als ein Knoten überschätzt den Ausgleich. Länderweise ohne Handel
  unterschätzt ihn. Beides zeigen, als Spanne.
- **Keine Betriebsgrenzen:** Sequent Peak kennt keine Turbinenleistung, Füllstandsgrenzen
  oder Netze. Er gibt eine Untergrenze für Energie, keine Aussage zur Leistung. Der
  Dispatch-Befund, dass in langen Dunkelflauten die Lieferleistung der H2-Speicher begrenzt
  und nicht deren Energie, zeigt die Grenze dieser Methode. Das muss im Text stehen.
- **Wahl der Schwelle** bestimmt das Ergebnis stark; deshalb als Kurve zeigen, nicht als
  eine Zahl.
- **Zuflüsse ohne E9** sind nicht wetterjahrkonsistent; dann nur „was wäre wenn“ möglich.

---

## 4. Frage 3: Wie stark unterschätzt Perfect Foresight die Dürrefolgen?

### Vorhanden

- Perfect-Foresight-Dispatch über ein ganzes hydrologisches Jahr.
- PyPSA 1.2.4 kann rollierend rechnen (`optimize_with_rolling_horizon`).
- Die TYNDP-Füllstandsgrenzen `MIN_RES`/`MAX_RES` je Woche wirken schon jetzt wie eine
  Regelkurve und begrenzen die Voraussicht. Das ist wichtig für die Deutung.
- LTM zeigt im Prinzip das andere Extrem (Speicher nur Tag für Tag), ist aber als
  Vergleichsmodell nicht brauchbar (andere Logik, Oracle, kein Wetterjahrbetrieb).

### Was fehlt

1. Der Runner lehnt `rolling_horizon` ab (`run_research_dispatch.py:87-91`) und verbietet
   das Zerschneiden des Jahres bei zyklischen Speichern (`:485`). Das muss für einen eigenen
   Modus geöffnet werden, mit festem Startfüllstand statt zyklischem Speicher.
2. **Wasserwerte oder Endfüllstände je Fenster.** Ohne sie leert ein myopisches Modell die
   Speicher am Ende jedes Fensters. Mögliche Quellen:
   - Regelkurve aus `MIN_RES`/`MAX_RES` oder aus den ENTSO-E-Füllständen (einfach);
   - Wasserwerte aus einem Perfect-Foresight-Lauf mit Klimamittel-Zuflüssen (Standard in
     der Praxis, aufwendiger);
   - Prognose der Zuflüsse: mittlere statt tatsächliche Zuflüsse für die Planung.
3. Mehrere Varianten: Fensterlänge (1 Tag, 1 Woche, 1 Monat), Prognose perfekt oder
   Klimamittel.
4. Vergleich ENS und Speicherverlauf gegen Perfect Foresight in denselben Wetterjahren.

### Konkrete Schritte

| Nr. | Schritt | Personentage | Rechenzeit |
|---|---|---|---|
| 1 | Rollierender Modus im Runner, nicht zyklischer Case, Tests | 3–4 | – |
| 2 | Regelkurve bzw. Wasserwerte als Endbedingung je Fenster | 3–5 | 1 Kalibrierlauf je Systemjahr |
| 3 | Läufe: 5–8 Winter × 3 Fensterlängen × 2 Prognosen ≈ 40 Läufe | 1 | grob 1–3-fache Zeit eines Jahreslaufs je Lauf, ≈ 1.000–3.000 Kernstunden |
| 4 | Auswertung und Text | 3–4 | – |
| | **Summe** | **10–15** (zusätzlich zu Frage 1, Schritte 1–3) | **≈ 1.000–3.000 Kernstunden** |

### Risiken

- **Methodisch heikel:** Das Ergebnis hängt fast ganz an der Wahl der Wasserwerte bzw. der
  Regelkurve. Gutachter werden genau das fragen. Ohne saubere Begründung ist die Zahl
  „PF unterschätzt um X %“ angreifbar.
- **Schon begrenzte Voraussicht:** Wegen der TYNDP-Wochengrenzen ist der heutige PF-Lauf
  keine reine Perfect Foresight. Der messbare Unterschied kann klein werden.
- **Numerik:** MOSEK braucht für schwere Jahre bis 105 GB und blieb einmal stehen
  (Dispatch-Bericht §7.8). Viele kurze Fenster sind leichter, aber der Aufbau je Fenster
  kostet Zeit.
- **Umfang:** Das ist eigentlich ein eigenes Methodenpaper.

---

## 5. Abhängigkeiten und Zeit

- **HPC-Wartung 23.11.–04.12.2026:** keine Rechnungen auf dem bwUniCluster.
- **E9** wartet auf den Endlauf (D1 freigegeben, Produktionslauf seit 20.11. fertig).
- **N3** (80 Dispatch-Jahre T10/T9) braucht die Freigabe des Nutzers und vorher die
  Dispatch-Fixes in `main` und den PV-Faktor-Fix B5 (Projektstand, Abschnitt B).
- **Neuheit:** Die Abgrenzung zu van der Most et al. (2024) und Ek Fälth et al. (2025) steht
  noch aus (Ideendatei, „Offene Fragen“). Sie entscheidet mit, welche der drei Fragen einen
  eigenen Beitrag liefert. Diese Prüfung macht der Literaturabgleich aus den
  Originalpapieren; ich habe hier keine Literaturaussagen ergänzt.

## 6. Empfehlung

| Frage | machbar? | Aufwand | Abhängig von | Wert für das Paper |
|---|---|---|---|---|
| 2 Speicherbedarf (Sequent Peak) | ja, sofort | 4–6 PT, kein HPC | nichts | hoch: verbindet Empirie (Wasser puffert) mit 81 Jahren Residuallast |
| 1 Dürre → ENS/LOLE | ja, nach E9 | 12–18 PT, 1.000–2.500 Kernstunden | E9, Merge, N3-Freigabe, HPC nach 04.12. | hoch, aber Risiko „Netz statt Wasser“ |
| 3 Perfect Foresight | nur mit neuer Methodik | +10–15 PT, 1.000–3.000 Kernstunden | Frage 1 plus Wasserwerte | eigenes Paper |

1. **Nicht „nur empirisch“, aber auch nicht alles.** Das empirische Ergebnis zeigt Relevanz,
   aber nicht Verfügbarkeit. Ein kleiner Modellteil schließt genau diese Lücke und ist mit
   Frage 2 fast ohne Risiko zu haben.
2. **Paperform „empirisch plus Modell“ mit Frage 2 als festem Teil** und **Frage 1 als
   zweitem Teil**, sobald E9 und N3 stehen. Frage 1 nutzt die ohnehin geplanten Läufe; dazu
   nur der kleine Stresstest.
3. **Frage 3 nicht in dieses Paper.** Höchstens als Diskussionspunkt: Das Modell nutzt
   Perfect Foresight mit TYNDP-Regelkurven, ein myopischer Betrieb würde die Folgen eher
   vergrößern. Als eigenes Folgepaper ist sie sinnvoll.
4. **Wenn Zeit knapp ist:** empirisch plus Frage 2 als kurzer Letter. Frage 1 und 3 dann ins
   Folgepaper. Das hängt an keiner HPC-Rechnung.
5. **Nächster Schritt vor jeder Rechnung:** Literaturabgleich abwarten, ob van der Most et al.
   (2024) Frage 1 oder 2 für Europa schon beantwortet. Danach E9-Endlauf anstoßen; er ist
   ohnehin freigegeben und nützt dem Detector-Projekt auch.

## Quellen im Dateisystem

- Empirie: `README.md`, `results/summary.txt` (dieses Repo).
- Idee und Backlog: `C:\Users\js2644\Documents\ideen\ideas\wasserkraft-energy-droughts.md`,
  `…\ideen\BACKLOG.md`.
- Detector: `C:\Users\js2644\Documents\dunkelflauten-detector-current\README.md`,
  `docs\outputs.md`, `docs\data.md`, `LTM_Funktionsuebersicht.md`, `RESUR_Uebersicht.md`.
- Berichte des Detector-Projekts (Ordner `Dunkelflaute-Detector` unter `Documents`):
  `Projektstand.md` (Stand 17.11.), `Projektstand_archiv_bis_2026-11-11.md`,
  `konsolidierung_2026-10-16\Konsolidierung.md`, `era5_hydro_2026-10-21\Bericht.md`
  (E9-Planung), `dispatch_fallpruefung_2026-10-21\Bericht.md` (§7.7–7.10).
- Dispatch: `C:\Users\js2644\Documents\open-tyndp-research` (`research/dispatch-fixes-20261109`,
  c878428d): `scripts\run_research_dispatch.py`, `scripts\build_research_hydro.py`,
  `docs\research_reference.md`, `config\config.research-dispatch.yaml`,
  `config\config.research-grid2040-ac127-daily.yaml`.
- E9-Code: `C:\Users\js2644\Documents\open-tyndp-research-era5-hydro`
  (`research/era5-hydro`, b776001d, 7b130b8e).
- LSDF: `…\climateData\hydro\era5_hydro\` (E9-Zwischenprodukte),
  `…\climateData\reanalysis\NetCDF\era5\surface\` (ERA5),
  `…\capacity_factors\dunkelflaute-detector\reference\era5\1945-2026\` (Detector-Läufe).
