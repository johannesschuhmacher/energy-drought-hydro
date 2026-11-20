# F2: Speicherbedarf bei gleichzeitiger Wind-, Solar- und Wasserknappheit

Stand: 20.11.2026. Rechnung: `sequent_peak.py`. Leistungen aus TYNDP 2026: `tyndp_capacities.py`.
Ergebnisse in `results/f2_*.csv` und `results/f2_summary.txt`, Abbildungen in `figures/f2_*.png`.
Alle Zahlen gelten für den Sequent-Peak-Algorithmus (SPA) ohne Speicherverluste, wenn nicht anders
angegeben. „Schlechtestes Jahr“ bezieht sich auf 81 hydrologische Jahre (Juni bis Mai, 1945/46 bis
2025/26).

## Kurzfassung

- **Mit dem steuerbaren Kraftwerkspark aus TYNDP 2026 und Europa als Kupferplatte ist der
  Speicherbedarf klein, solange Wasserkraft da ist:** im schlechtesten Jahr 5 / 14 / 51 TWh
  (Systemjahre 2030 / 2040 / 2050). Ohne Wasserkraft sind es 38 / 69 / 152 TWh.
  - Das Wasser senkt den Bedarf also um den Faktor 8 / 5 / 3, absolut um 33 / 55 / 101 TWh.
  - Der Bedarf mit Wasser liegt weit unter der Energie der vorhandenen Speicherseen und
    Pumpspeicher (202–204 TWh). Neuer Langzeitspeicher wäre dann rechnerisch nicht nötig.
- **Die trockenste TYNDP-Stichprobe ändert wenig:** +1 / +1 / +12 TWh gegenüber normalem Zufluss.
  - Der Grund ist nicht, dass Trockenheit egal wäre. Die 30 TYNDP-Stichproben sind dafür zu wenig
    trocken: Die trockenste hat 7–10 % weniger Zufluss als das Mittel der Stichproben. Beobachtet
    lag die Wasserkraft der 26 ENTSO-E-Länder 2022/23 bei 406 TWh, 11 % unter dem Mittel
    2015–2025 (457 TWh). Ein Jahr wie 2022 ist in den Stichproben kaum enthalten.
  - Dazu kommt: Der SPA zählt nur das Defizit während des Ereignisses (rund 100 Tage). Ein
    Jahreszufluss, der 45–59 TWh kleiner ist, fehlt im Winter nur zum Teil.
- **Ohne Handel (jedes Land als Insel) ist der Bedarf um ein Vielfaches größer** als in der
  Kupferplatte: 128 / 185 / 346 TWh mit Wasser, 315 / 380 / 557 TWh ohne Wasser. Das Wasser spart
  hier 187–211 TWh. Mehrere Länder (BE, LU, SK, je nach Jahr CZ, HR, NO, BA, LV, PT) sind dabei
  allein nicht ausgeglichen. Ihr „Speicherbedarf“ ist zum großen Teil ein Importbedarf.
- **Der Engpass ist eher die Leistung als die Energie.** Im schlechtesten Jahr muss der Speicher
  in der Kupferplatte bis 490 GW liefern (2050). Wasserstoffturbinen und Wasserkraft haben
  zusammen etwa 305 GW. Die SPA-Zahlen sind deshalb eine Untergrenze für Energie, keine
  Aussage über Versorgungssicherheit.
- **Der Winter 1962/63 bestimmt fast alle Maxima:** Ereignis von Mitte November 1962 bis Ende
  Februar 1963, etwa 100 Tage. Im Zeitraum von Kittel, Roth & Schill (1982–2016) sind es 1984/85
  und, für 2050 mit TYNDP-Park, wie bei ihnen 1996/97.
- **Gegenprobe mit ENTSO-E 2015–2025:** Die Annahme des Modells (Zufluss fließt verlustfrei in den
  Speicher) gibt fast denselben Speicherbedarf wie die tatsächlich beobachtete Wasserkraft. Ohne
  Wasser wäre der Bedarf vier- bis fünfmal so groß. Die Methode überschätzt den Beitrag des
  Wassers also nicht grob.

**Empfehlung:** F2 ist als Teil des Papers tragfähig. Die Kernaussage lautet: Wasserkraft macht in
TYNDP-Systemen den größten Teil des saisonalen Speicherbedarfs überflüssig, und zwar in einer
Größenordnung, die Kittel, Roth & Schill nicht abbilden. Die Frage „wie viel mehr bei echter
Dürre“ beantworten die TYNDP-Stichproben aber nicht. Dafür braucht es E9-Zuflüsse oder als
schnellen Zwischenschritt einen Stresstest mit Zufluss −10 bis −30 % (2022/23 lag bei etwa −11 %
gegenüber 2015–2025). Der Stresstest ist mit
diesem Skript in wenigen Minuten machbar (siehe „Nächste Schritte“).

## Methode

### Sequent Peak nach Kittel & Schill (2024)

Kittel & Schill (2024, Environ. Res.: Energy 1, 035007, im Volltext gelesen) empfehlen für
Residuallast den Sequent-Peak-Algorithmus (SPA, Gl. 7) und eine Variante mit Speicherverlusten
(SPAadj, Gl. 8, S. 11–12). Der SPA summiert das Defizit über die Zeit auf, mit Überschüssen als
Gegenbuchung, und schneidet bei null ab. Das Maximum ist die Energie, die ein Speicher ohne Leistungs-
und Volumengrenzen liefern müsste (Fußnote 10).

**Hinweis zu Gl. 8:** Gedruckt steht dort rl_adj = rl / eff für rl < 0. Damit würde der Überschuss
größer statt kleiner. Abbildung 5 (die „adjusted residual load“ liegt näher an null) und Fußnote 11
(die Verluste werden dem Laden zugerechnet) zeigen aber rl · eff. Ich rechne mit rl · eff.

### Unsere Erweiterung um Wasserkraft und gesicherte Leistung

Für jede Stunde t (alle Größen in MW, K in MWh):

```
n(t) = RL(t) − ROR(t)                    Nettolast nach Laufwasser
D(t) = max(0, n(t) − F)                  Defizit, das der Speicher decken muss
C(t) = I(t) + η · max(0, −n(t))          Laden: Speicherzufluss verlustfrei,
                                         Wind-/PV-Überschuss mit Wirkungsgrad η (Gl. 8)
K(t) = max(0, K(t−1) + D(t) − C(t))      Sequent-Peak-Reihe (Gl. 7)
```

- **RL**: Residuallast = Last − Wind − PV, stündlich, 33 Länder, Wetterjahre 1945–2026, aus dem
  Dunkelflauten-Detector (Läufe `era5__tyndp2026-ntplus20{30,40,50}__…__20261118`). Die
  Europa-Reihe ist genau die Summe der Länder (geprüft).
- **ROR**: Zufluss von Laufwasser und Pondage, je Knoten auf die Turbinenleistung begrenzt (der Rest
  ist Überlauf). Er wird sofort genutzt.
- **I**: Zufluss der Speicherseen und offenen Pumpspeicher. Er geht verlustfrei in den Speicher,
  denn Wasser im eigenen Becken verliert nichts. Knoten ohne Turbinenleistung (NON1/NOS1 offener
  Pumpspeicher, SI00 Speicher) bekommen wie im Dispatch-Case keinen nutzbaren Zufluss.
- **F**: gesicherte Leistung. Sie deckt Last, lädt aber keinen Speicher. Sonst könnten
  Gaskraftwerke den Speicher über Monate füllen, und der Bedarf würde rechnerisch verschwinden.
- **η**: 1,0 für SPA, 0,4 für SPAadj. 0,4 ist meine Annahme für die Rückverstromung über Wasserstoff
  (Elektrolyse 0,7 wie im Dispatch-Case, Rückverstromung etwa 0,57). Die PEMMDB-Wirkungsgrade im
  Inventar sind nur Platzhalter (1,0) und dafür nicht nutzbar.
- **Ergebnis je Jahr**: Speicherbedarf = max K; Ereignisdauer = Zeit vom letzten K = 0 bis zum
  Maximum (wie bei Kittel & Schill). K startet am 1. Juni jedes Jahres bei null, also mit vollem
  Speicher (wie der Dispatch-Case; Kittel, Roth & Schill rechnen ebenfalls von Sommer zu Sommer).
- **Jahresbilanz**: Ein zweiter Lauf trägt K über die Jahre weiter. Bleibt das Maximum dabei gleich
  (Toleranz 1 %), ist die Bilanz geschlossen. Wächst K von Jahr zu Jahr, fehlt Energie und nicht
  Speicher. Solche Fälle sind in Tabellen und Abbildungen markiert (`balanced = False`, blass).
- Mit F = 0, ohne Wasser und η = 1 ist die Rechnung genau Gl. 7 von Kittel & Schill. Ein kleines
  Handbeispiel ist beim Schreiben geprüft worden.

### Gesicherte Leistung

Aus TYNDP 2026 National Trends+ (PEMMDB 2.X und KPI-Dashboard, gelesen mit den Funktionen des
Dispatch-Repos; für 2040 identisch mit dem Inventar des Dispatch-Case):

| GW | 2030 | 2040 | 2050 |
|---|---:|---:|---:|
| Kernkraft | 103 | 131 | 129 |
| Fossil (Kohle, Gas, Öl, auch CCS) | 280 | 154 | 113 |
| Sonstige nicht erneuerbare | – | 22 | – |
| Adequacy Units (KPI-Dashboard) | 5 | 48 | 16 |
| Biomasse und sonstige erneuerbare | 45 | 42 | 41 |
| **F „TYNDP-Park“** = 0,9 · (thermisch) + 0,8 · (Biomasse) | **385** | **352** | **265** |
| **F „nur Biomasse“** = 0,8 · Biomasse | **36** | **33** | **32** |
| nicht in F: Wasserstoffturbinen | 3 | 84 | 104 |
| nicht in F: Batterien (Entladeleistung) | 115 | 250 | 364 |
| Speicherseen + Pumpspeicher, Energie [TWh] | 202 | 203 | 204 |

Die Verfügbarkeiten 0,9 und 0,8 stammen aus dem Dispatch-Case. Wasserstoffturbinen, Batterien,
geschlossene Pumpspeicher und DSR zählen nicht zu F. Sie verschieben oder rückverstromen Energie,
sie erzeugen keine. Die Wasserstoffturbinen sind gerade die Entladeseite des Speichers, den der SPA
bemisst. Zusätzlich gibt es eine Kurve über F von 0 bis 600 GW.

### Zuflussvarianten

TYNDP-2026-Stichproben (Dispatch-Repo, `Hydro Inflows`, 30 Stichproben je Systemjahr: WS001–030,
WS061–090, WS091–120). Tageswerte (Laufwasser, Pondage) bzw. Wochenwerte (Speicher, offene
Pumpspeicher), gleichmäßig auf die Stunden verteilt.

| TWh/a, 33 Länder | 2030 | 2040 | 2050 |
|---|---:|---:|---:|
| normal (Mittel der 30 Stichproben, nach Überlauf) | 556 | 571 | 568 |
| trocken (Stichprobe mit dem kleinsten Europa-Jahreszufluss) | 511 (WS021) | 512 (WS090) | 525 (WS118) |
| ohne Wasserkraft | 0 | 0 | 0 |

Für einzelne Länder ist „trocken“ ihre eigene trockenste Stichprobe. Für die Summe der Inseln gilt die
europäisch trockenste, damit alle Länder dasselbe Wetter haben. Jedes Wetterjahr bekommt dasselbe
Jahresprofil, denn TYNDP-Stichproben gehören zu keinem ERA5-Jahr. Für E9-Zuflüsse muss nur die
Funktion `expand_doy` durch eine Reihe mit Datum ersetzt werden. Der Rest bleibt gleich.

### Räumlich

- **Kupferplatte:** Residuallast, Zufluss und F werden vor dem SPA über 33 Länder summiert.
  Das ist der günstigste Fall, mit unbegrenztem Austausch.
- **Inseln:** SPA je Land ohne Handel. Die Summe der nationalen Maxima ist der ungünstigste Fall.
  Beides zusammen ergibt die Spanne.

## Ergebnisse

### Europa als Kupferplatte, TYNDP-Park

| TWh (SPA, η = 1) | 2030 | 2040 | 2050 |
|---|---:|---:|---:|
| ohne Wasserkraft: Median / schlechtestes Jahr | 12 / 38 | 15 / 69 | 40 / 152 |
| trocken: Median / schlechtestes Jahr | 0,4 / 5,5 | 3,6 / 15 | 15 / 63 |
| normal: Median / schlechtestes Jahr | 0,4 / 4,8 | 3,0 / 14 | 13 / 51 |
| Beitrag des Wassers (ohne − normal), schlechtestes Jahr | 33 | 55 | 101 |
| Mehrbedarf trocken − normal, schlechtestes Jahr | 0,7 | 0,8 | 12 |
| über die vorhandenen 202–204 TWh hinaus, mit Wasser | 0 | 0 | 0 |
| SPAadj (η = 0,4): ohne / trocken / normal, schlechtestes Jahr | 38 / 5,5 / 4,8 | 74 / 15 / 14 | 166 / 74 / 62 |
| größte nötige Speicherleistung (normal) [GW] | 192 | 369 | 490 |

- **Ereignisse:** Ohne Wasser ist 1962/63 das schlechteste Jahr. 2050 dauert das Ereignis vom
  11.11.1962 bis 26.2.1963 (107 Tage), mit Wasser vom 20.11.1962 bis 26.2.1963 (98 Tage). Mit
  Wasser ist es 2030 und 2040 der Januar 1985 (5 bzw. 13 Tage): Das Wasser glättet lange Ereignisse
  so weit, dass kurze, extreme Kälteperioden übrig bleiben.
- **Bilanz:** Mit TYNDP-Park sind alle Fälle geschlossen, das heißt, der Speicher wird innerhalb
  eines Jahres wieder voll. Einzige Ausnahme: 2030 ohne Wasser mit η = 0,4 (knapp).
- **Verluste:** SPAadj ändert mit TYNDP-Park wenig (+0–14 TWh). Die Defizite werden zum größten
  Teil mit Wasser ausgeglichen, nur zum kleineren mit Wind-/PV-Überschuss.

### Europa als Kupferplatte, nur Biomasse (nahe an Kittel, Roth & Schill)

| TWh (SPA, η = 1), schlechtestes Jahr (Median) | 2030 | 2040 | 2050 |
|---|---:|---:|---:|
| ohne Wasserkraft | 1.471 (1.316)* | 768 (488)* | 650 (365)* |
| trocken | 978 (828)* | 557 (306)* | 471 (219) |
| normal | 943 (791)* | 531 (286)* | 455 (203) |
| normal, über 204 TWh Wasserspeicher hinaus | – | – | 251 |

\* Jahresbilanz nicht geschlossen: Hier fehlt Energie, nicht Speicher. 2030 und 2040 sind die
Systeme ohne thermische Kraftwerke schlicht unterversorgt. Erst 2050 schließt die Bilanz mit
Wasser, aber nur ohne Speicherverluste. Mit η = 0,4 ist sie auch 2050 offen.

### Länder als Inseln, TYNDP-Park

| TWh (SPA, η = 1), Summe der Länder, schlechtestes Jahr (Median) | 2030 | 2040 | 2050 |
|---|---:|---:|---:|
| ohne Wasserkraft | 315 (261) | 380 (299) | 557 (407) |
| trocken (europäisch trockenste Stichprobe) | 121 (79) | 195 (126) | 355 (216) |
| normal | 128 (86) | 185 (116) | 346 (209) |
| normal, über die nationalen Wasserspeicher hinaus | 46 | 98 | 258 |
| Länder mit offener Bilanz (normal) | BE CZ LU NO SK | BE CZ HR LU NO SK | BA BE HR LU LV PT SK |

Ausgewählte Länder, normal, schlechtestes Jahr [TWh] (in Klammern Speicherseen und Pumpspeicher
des Landes):

| Land | 2030 | 2040 | 2050 | Bemerkung |
|---|---:|---:|---:|---|
| DE | 11 (1,3) | 20 (1,3) | 80 (1,3) | 2050 nur 6 GW gesichert, der Rest ist H2 |
| NL | 8 | 30 | 46 | |
| BE | 14* | 24* | 70* | offene Bilanz: Importland |
| FR | 3 (10) | 2 (10) | 12 (10) | |
| GB | 0,2 | 6 | 7 | |
| NO | 52* (95) | 51* (96) | 43 (96) | * K wächst über Jahre, weil die Schneeschmelze erst im Juni kommt |
| SE | 16 (32) | 22 (32) | 12 (32) | |
| AT | 2 (3) | 6 (3) | 9 (3) | |
| CH | 9 (11) | 12 (11) | 15 (11) | |
| ES, IT, PL | ≤ 1 | ≤ 2 | 3, 4, 6 | |

- Der Unterschied Kupferplatte gegen Inseln ist groß (2050: 51 gegen 346 TWh). Ein großer Teil
  der Inselsumme kommt aus Ländern ohne eigenes Wasser und mit wenig gesicherter Leistung (DE, NL,
  BE). Dort fehlt im Inselfall Energie, die in der Kupferplatte aus den Alpen und Skandinavien
  kommt.
- „Trocken“ liegt bei den Inseln 2030 knapp unter „normal“. Die europäisch trockenste Stichprobe
  ist nur im Jahresmittel trocken, nicht in jedem Land und nicht in jedem Winter.

### Speicherbedarf gegen gesicherte Leistung

![Speicherbedarf gegen gesicherte Leistung](../figures/f2_storage_vs_firm.png)

Europa als Kupferplatte. Oben SPA, unten SPAadj (η = 0,4). Durchgezogen: schlechtestes Jahr,
gestrichelt: Median, blass: Jahresbilanz offen. Senkrechte Linien: nur Biomasse und TYNDP-Park.

- Die Kurven fallen steil: Im Bereich des TYNDP-Parks halbieren 40 GW mehr gesicherte Leistung
  den Bedarf ungefähr (2050: 98 → 52 → 29 TWh bei 225 / 265 / 305 GW).
- Die Lücke zwischen „ohne Wasser“ (grau) und „normal“ (blau) entspricht beim TYNDP-Park
  81 / 105 / 106 GW gesicherter Leistung (2030 / 2040 / 2050). So viel Kraftwerksleistung braucht
  es ohne Wasser für denselben Speicherbedarf.
- Trocken (orange) liegt dicht bei normal, siehe Grenzen der Stichproben.

![Beitrag des Wassers](../figures/f2_water_contribution.png)

### Gegenprobe mit ENTSO-E 2015–2025

Heutiges System, 26 Länder (Panel des empirischen Teils), Tagesmittel aus `results/europe_daily.csv`
(die stündlichen Rohdaten liegen nicht lokal vor). 41 Lücken von 1–11 Tagen sind linear gefüllt.
Hydrologische Jahre 2015/16 bis 2024/25.

- **Energie:** Beobachtete Wasserkraft (Laufwasser + Speicher + Pumpspeicher netto)
  406–499 TWh/a, am wenigsten 2022/23. TYNDP-2030-Zufluss derselben Länder: 519 (normal), 484
  (trockenste Stichprobe). Das Niveau passt. Die trockenste Stichprobe ist aber milder als 2022.
- **Speicherbedarf** bei derselben gesicherten Leistung (Beispiel F = 250 GW, etwa die heutige
  Kern- und fossile Leistung im 99. Perzentil): beobachtete Wasserkraft 64 TWh, Modellannahme
  (TYNDP-Zufluss verlustfrei in den Speicher) 69 TWh, ohne Wasser 308 TWh.

![ENTSO-E-Gegenprobe](../figures/f2_entsoe_check.png)

**Deutung:** Die Modellannahme bildet den Puffer des Wassers ähnlich ab, wie er tatsächlich
gefahren wurde. Bei hoher gesicherter Leistung (ab etwa 270 GW) liegt die beobachtete Kurve sogar
darunter, weil die Betreiber kurze Spitzen gezielt mit Speicherwasser fahren. Die Tageswerte
glätten Stundenspitzen; das unterschätzt den Bedarf etwas.

## Vergleich mit Kittel, Roth & Schill (2026)

Kittel, Roth & Schill (2026, Nat. Commun. 17, 4210, im Volltext gelesen) finden für ein
vollständig erneuerbares Europa 2050 (35 Wetterjahre 1982–2016) einen Bedarf an Langzeitspeicher
von 91 (159) TWh als Kupferplatte und 232 (378) TWh als Inseln, Median (Maximum). Das Maximum liegt
immer im Wetterjahr 1996/97 (S. 5). Hydro-Dürren schließen sie aus (S. 13). Die Wasserkraft hat
feste Leistung und Speicher aus ERAA 2021.

| | Kittel, Roth & Schill 2026 | hier, 2050, gleiche Wetterjahre 1982/83–2015/16 |
|---|---|---|
| Kupferplatte | 91 (159) TWh | nur Biomasse, normal: 174 (347) TWh, schlechtestes 1984/85; TYNDP-Park: 13 (47) TWh, schlechtestes 1996/97 |
| Inseln | 232 (378) TWh | TYNDP-Park, normal: 204 (271) TWh |
| schlechtestes Jahr | 1996/97 | 1984/85 (nur Biomasse) bzw. 1996/97 (TYNDP-Park); über 81 Jahre 1962/63 |

- **Nicht direkt vergleichbar.** Kittel, Roth & Schill optimieren den Ausbau von Wind, PV, Speicher
  und Netz (Überbau senkt den Speicherbedarf). Hier ist der TYNDP-Park fest vorgegeben, und die
  Residuallast hat eine Spitze von 778 GW (Wärmepumpen in NT+ 2050). Unser Fall „nur Biomasse“
  liegt deshalb etwa doppelt so hoch, der Fall „TYNDP-Park“ weit darunter.
- **Was neu ist:** Der Unterschied zwischen „ohne Wasser“ und „normal“ ist in allen Fällen groß
  (Kupferplatte 2050: 101 TWh, Inseln: 211 TWh). Das liegt in derselben Größenordnung wie der
  gesamte Speicherbedarf bei Kittel, Roth & Schill. Wasserkraft ist also kein Randposten. Ihre
  Annahme, Hydro-Dürren seien nachrangig, prüft diese Rechnung aber noch nicht wirklich, weil die
  TYNDP-Stichproben zu wenig trocken sind.
- **1962/63** liegt außerhalb ihres Zeitraums und übertrifft 1996/97 in unseren Läufen deutlich
  (2050, TYNDP-Park, ohne Wasser: 152 gegen 110 TWh im Zeitraum 1982–2016). Die 81 Detector-Jahre
  sind hier ein echter Mehrwert.

## Grenzen

- **Keine Leistungsgrenzen.** Der SPA kennt keine Turbinen-, Pump- oder Elektrolyseleistung. 2050
  müsste der Speicher in der Kupferplatte bis 490 GW liefern. Wasserstoffturbinen (104 GW),
  Speicher- und Pumpspeicherturbinen (etwa 200 GW) und Batterien (364 GW, aber nur Stunden) müssten
  das gemeinsam schaffen. Das zeigt erst ein Dispatch.
- **Keine Netzgrenzen.** Die Kupferplatte überschätzt den Ausgleich, die Inseln unterschätzen ihn.
  Die Wahrheit liegt dazwischen. Kittel, Roth & Schill finden mit TYNDP-Netz Werte nahe der
  Inselsumme (206 gegen 232 TWh im Median).
- **Kein Volumenlimit für Wasserspeicher.** Der Zufluss darf beliebig gespeichert werden. Mit
  TYNDP-Park liegt K weit unter den 202–204 TWh Speichervolumen, das ist unkritisch. Auf
  Länderebene ist es geprüft (`k_net`).
- **Wasser kann Strom „laden“.** Im SPA kann ein Wind-/PV-Überschuss den Speicher füllen. Bei
  Speicherseen geht das nur, indem man Wasser zurückhält, also nur bis zur Höhe des aktuellen
  Zuflusses. Das überschätzt die Flexibilität etwas. Bei TYNDP-Park spielt es kaum eine Rolle
  (SPAadj ändert wenig).
- **Perfekte Voraussicht** steckt im SPA: Das Maximum ist der Bedarf eines idealen Betreibers.
  Ein myopischer Betrieb (F3) bräuchte mehr.
- **Zuflüsse nicht wetterjahrkonsistent.** Jedes der 81 Wetterjahre bekommt dasselbe Zuflussprofil.
  Kalte, windarme Winter und trockene Jahre fallen also nicht wie in der Realität zusammen. Erst E9
  zeigt die echte Gleichzeitigkeit.
- **Stichproben zu wenig trocken.** Die trockenste TYNDP-Stichprobe hat 7–10 % weniger Zufluss als
  das Mittel. 2022/23 lag die beobachtete Wasserkraft 11 % unter dem Mittel 2015–2025, im
  Kalenderjahr 2022 bei Speichern und Pumpspeichern 12 % unter 2015–2021 (`README.md`).
- **Gesicherte Leistung** ist eine konstante Verfügbarkeit (0,9 bzw. 0,8), ohne Ausfälle in
  Kälteperioden, ohne Brennstoffgrenzen und ohne Importe von außerhalb der 33 Länder.
- **Tageszuflüsse** sind gleichmäßig auf 24 Stunden verteilt. Für den saisonalen Speicherbedarf
  ist das unerheblich.

## Nächste Schritte

1. **Stresstest Zufluss −10 / −20 / −30 %** (Niveau 2022 und darüber), als vierte Zuflussvariante.
   Das sind wenige Zeilen in `hydro_variants` und Minuten Rechenzeit. Dann gibt es eine Aussage
   „ab welchem Zuflussdefizit wird Wasser zum Speicherproblem“ ohne E9.
2. **E9-Zuflüsse einsetzen**, sobald sie für 1945–2025 vorliegen: `expand_doy` durch die Reihe mit
   Datum ersetzen. Dann sind Kälte, Windflaute und Trockenheit gleichzeitig.
3. **Leistung prüfen:** Den Winter 1962/63 (und 1984/85, 1996/97) mit dem Dispatch rechnen, mit und
   ohne Wasser. Das verbindet F2 mit F1.

## Dateien

| Datei | Inhalt |
|---|---|
| `results/tyndp2026_capacities.csv` | Leistungen und Speicherenergie je Knoten und Gruppe, 2030/2040/2050 |
| `results/f2_europe_curve.csv` | Kupferplatte: Bedarf gegen gesicherte Leistung (0–600 GW), je Systemjahr, Zufluss, η |
| `results/f2_europe_islands.csv` | Kupferplatte und Inselsumme für F = keine / nur Biomasse / TYNDP-Park |
| `results/f2_countries.csv` | dasselbe je Land (Zufluss auch `dry_eu` = europäisch trockenste Stichprobe) |
| `results/f2_yearly.csv` | je hydrologisches Jahr: Bedarf, Ereignisbeginn, Spitze, Dauer |
| `results/f2_entsoe_check.csv` | Gegenprobe ENTSO-E |
| `results/f2_summary.txt` | Kennzahlen aus dem letzten Lauf |

Spalten: `k_*_twh` Speicherbedarf, `k_net_*` Bedarf über die vorhandenen Wasserspeicher hinaus,
`krs_*` dasselbe für die Wetterjahre 1982/83–2015/16, `d_max_gw` größte nötige Speicherleistung,
`balanced` Jahresbilanz geschlossen.

Ausführen (Laufzeit etwa 6 Minuten, LSDF-Zugang nötig):

```bash
uv run python sequent_peak.py
```

Die Leistungen neu lesen (nur nötig, wenn sich die TYNDP-Daten ändern; braucht die Pixi-Umgebung von
`open-tyndp-research`, dort wird nichts geschrieben):

```bash
C:/Users/js2644/Documents/open-tyndp-research/.pixi/envs/open-tyndp/python.exe tyndp_capacities.py
```

## Quellen

- Kittel, M. & Schill, W.-P. (2024). Measuring the Dunkelflaute: how (not) to analyze variable
  renewable energy shortage. *Environmental Research: Energy* 1(3), 035007.
  https://doi.org/10.1088/2753-3751/ad6dfc (Zotero, Volltext; Gl. 7–8, Abb. 5, Fußnoten 10–11)
- Kittel, M., Roth, A. & Schill, W.-P. (2026). Long-duration electricity storage needs for coping
  with Dunkelflaute events in Europe. *Nature Communications* 17, 4210.
  https://doi.org/10.1038/s41467-026-72681-5 (Zotero, Volltext; S. 5, 13–15)
- TYNDP 2026 National Trends+: PEMMDB 2.X, Hydro Inflows, NT+ KPI Dashboard (Archiv 2026-08-21 im
  Dispatch-Repo `open-tyndp-research`).
- Dunkelflauten-Detector, Läufe vom 18.11.2026 (LSDF).
