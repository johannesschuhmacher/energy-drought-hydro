# Literaturabgleich: Wasserkraft als Puffer in europäischen Energy Droughts

Stand: 20.11.2026. Grundlage sind die Volltexte der unten genannten Arbeiten. Seitenangaben beziehen sich auf die Zeitschriftenpaginierung, beim ERAA-Dokument auf die gedruckte Seitenzahl. Abgeglichen wird gegen den eigenen Befund in `README.md` und `results/summary.txt`.

## Kurzfassung

1. **Keine der sechs Arbeiten wertet den beobachteten Einsatz von Wasserkraft in Energy Droughts aus.** Alle arbeiten mit Modellen. ENTSO-E-Beobachtungen dienen dort nur zur Kalibrierung:
   - van der Most: Lastregression und Kapazitätsfaktor,
   - Raynaud: Lastfunktion,
   - ERAA: Training der Hydro-Zuflussmodelle.
   Unser Kernbefund ist damit neu: Auf europäischer Ebene, aus Beobachtungsdaten und auf Ereignisebene decken Speicher- und Pumpspeicherwasserkraft rund 16 % der zusätzlichen Residuallast, etwa so viel wie die Kernkraft.
2. **Dass der Speicherfüllstand den Puffer begrenzt, ist als Mechanismus bekannt, aber nur aus Modellen.**
   - van der Most et al. 2024: niedrige Füllung erhöht das Risiko eines Winterereignisses um das 3,6- bis 4,4-Fache.
   - Ek Fälth et al. 2025: von November bis März geringere Dauerleistung wegen abgesenkter Speicher.
   Unsere Befunde (ρ = 0,71; 3–4 GW weniger bei gleicher Residuallast) sind die erste beobachtungsbasierte, europaweite Bestätigung, soweit diese Arbeiten und ihre Literaturverzeichnisse reichen.
3. **F1 (ab wann wird hydrologische Dürre zum ENS-Problem?) ist offen.** Kittel, Roth & Schill (2026, S. 13) schließen Wasserkraftdürren ausdrücklich aus. Sie halten es für unwahrscheinlich, dass diese ihre Ergebnisse qualitativ ändern. Diese Annahme können wir direkt prüfen, und das ist der stärkste Aufhänger für den Modellteil.
4. **F2 (Speicherbedarf bei gleichzeitiger Wind-, Solar- und Wasserknappheit) ist methodisch vorbereitet, aber nicht beantwortet.**
   - Den Sequent-Peak-Ansatz für Residuallast gibt es bei Kittel & Schill 2024.
   - Den Speicherbedarf ohne Hydro-Dürre gibt es bei Kittel et al. 2026: Median 91–232 TWh, Maximum 159–385 TWh, je nach Netz.
   Neu wäre nur die Kopplung mit hydrologischer Variabilität. Das ist ein solider, aber eher inkrementeller Beitrag.
5. **F3 (Perfect Foresight) wird in den gelesenen Arbeiten nirgends quantifiziert, aber mehrfach als Schwachstelle benannt.**
   - ERAA nimmt ausdrücklich eine perfekte Allokation der Wasserspeicher innerhalb des Jahres an (§1.3, S. 7).
   - Kittel et al. 2026 nennen ihre Speicherergebnisse wegen Perfect Foresight „benchmark solutions“ (S. 12).
   - Ek Fälth et al. 2025 schreiben, Perfect Foresight überschätze die Dauerleistung (S. 7).
   Die Relevanz ist damit gut belegt. Bevor wir Neuheit beanspruchen, braucht es aber eine gezielte Suche in der Literatur zu Speicherbewirtschaftung und Wasserwerten.
6. **Methodischer Angriffspunkt:** Kittel & Schill (2024) raten von festen gleitenden Mittelungsfenstern ab. Perzentilschwellen auf der Residuallast halten sie für „counter-intuitive“. Unsere Ereignisdefinition (7-Tage-Mittel, jährliches 90. Perzentil) braucht deshalb eine Begründung und eine Robustheitsprüfung (siehe Abschnitt „Methodische Hinweise“).

**Empfehlung:** Der Neuheitsbeitrag sollte als **empirischer Kern plus gezielter Modelltest** formuliert werden. Empirisch wird zum ersten Mal beobachtet gezeigt, wie groß der Wasserkraftpuffer in europäischen Ereignissen ist und wie er mit dem Füllstand schrumpft. Im Modellteil prüfen wir die in der Literatur verbreitete Annahme, dass hydrologische Dürren für Versorgungssicherheit und Speicherbedarf nachrangig sind. Dazu quantifizieren wir, wie stark Perfect Foresight im Speicherbetrieb die Folgen verdeckt. F1 und F3 sollten zusammen den Modellteil tragen, F2 kann als Nebenergebnis mitlaufen. Formulierungsvorschlag am Ende.

## Übersicht

| Arbeit | Daten | Länder, Zeitraum | Wasserkraft | Foresight | ENS | Beobachteter Einsatz |
|---|---|---|---|---|---|---|
| van der Most et al. 2024 | Klimamodell KNMI-LENTIS, 1.600 Jahre | NO, FR, IT, ES, SE; Klima 2000–2009 | Laufwasser und Speicher national, Dispatch als lineare Optimierung | begrenzt: 42 Tage konkret, danach Ensemblemittel | nein | nein (nur Kalibrierung) |
| Ek Fälth et al. 2025 | Betreiberdaten, Zuflüsse, Nord-Pool-Preise | Schweden, 2016–2020 | Kaskaden, Fallhöhe, Turbinen, Durchflussgrenzen | perfekt über ein Jahr | nein | nein (nur Parametrisierung) |
| Kittel & Schill 2024 | keine (Methodenpapier) | – | – | – | – | – |
| Kittel & Schill 2026 | PECD 2021.3, 38 Wetterjahre | 34 Länder, 1982–2019 | nicht im Fokus | nicht spezifiziert | nein | nein |
| Kittel, Roth & Schill 2026 | PECD 2021.3, 35 Wetterjahre; Zufluss aus ERAA 2021 | 33 Länder, 1982–2016 | Speicher, Laufwasser, Pumpspeicher mit fester Kapazität; **keine Hydro-Dürren** | perfekt über ein Jahr | nur VoLL-Sensitivität im Supplement | nein |
| Raynaud et al. 2018 | Pseudo-Beobachtungen, 30 Jahre | 12 Regionen, 1983–2012 | **nur Laufwasser** | einfache Tagesbilanzregel | nein (ESD als Ersatzgröße) | nein |
| ERAA 2025, Annex 2 | 36 projizierte Klimajahre (PECD 4.2, SSP2-4.5) | Europa, Zieljahre 2028–2035 | fünf Hydrokategorien, weiche Füllstandstrajektorien | **perfekt innerhalb des Jahres** | ja (LOLE, EENS) | nur Training der Zuflussmodelle |
| Franzmann et al. 2026 | ERA5, 20 Wetterjahre | 250 Regionen, Zieljahr 2050 | **keine Wasserkraft im Modell** | nicht im Text | ja (Lastverlust über VoLL) | nein |

## 1. van der Most et al. 2024, Nature Energy

**Daten.**
- Klimamodell KNMI-LENTIS (EC-Earth3): 160 Läufe zu je 10 Jahren Gegenwartsklima (Zeitscheibe 2000–2009), zusammen 1.600 Jahre in Tagesauflösung, ohne Bias-Korrektur (S. 1481, Methods).
- Fünf Länder: NO, FR, IT, ES, SE. Die Schweiz wurde nach einer Robustheitsprüfung ausgeschlossen (S. 1475).
- Kapazitäten von 2020.
- ENTSO-E nur zur Kalibrierung der Last-Temperatur-Regression und des Kapazitätsfaktors (S. 1481).

**Methode.**
- Residuallast = Nachfrage minus erneuerbare Erzeugung (S. 1474).
- Persistent Energy Drought: Residuallast mehrere Tage über dem saisonalen 97. Perzentil, mit getrennten Schwellen für Winter (Okt–Mai) und Sommer. Ein Ereignis endet erst nach mehr als drei Tagen unter der Schwelle. Gewertet werden die 160 längsten Ereignisse.
- Zusätzlich Energy Drought Windows: 30-Tage- bzw. Monatsfenster mit der höchsten mittleren Residuallast (S. 1482).
- Speicherwasserkraft: nationale lineare Optimierung, die der Residuallast folgt. Sie rückt in 28-Tage-Schritten vor, die ersten 42 Tage mit den konkreten Daten, danach mit dem Ensemblemittel. So soll Perfect Foresight vermieden werden (S. 1482).
- Kein Netz, keine anderen steuerbaren Kraftwerke, keine ENS (S. 1480).

**Ergebnisse.**
- Drei zeitlich zusammengesetzte Mechanismen:
  1. Geringe Zuflüsse im Frühjahr vervierfachen die Wahrscheinlichkeit langer Ereignisse (Abstract, S. 1474; in Italien bis zum 4,1-Fachen für Sommerereignisse, S. 1477).
  2. Geringe Speicherfüllung erhöht das Risiko eines Winterereignisses, in Norwegen um das 3,6-Fache, sonst bis zum 4,4-Fachen (S. 1478).
  3. Nach einem Winterereignis verdoppelt sich fast das Risiko sehr geringer Frühjahrszuflüsse (S. 1479).
- Speicher bleiben bis zu drei Jahre nach einem Winterereignis unter normal (S. 1479).
- In Norwegen und Schweden können Ereignisse länger als 150 Tage dauern (S. 1475).
- Ereignisse fallen überwiegend in den Winter (S. 1476).

**Bezug zu uns.**
- Das ist das wichtigste Vergleichspaper. Es zeigt im Modell, dass niedrige Speicher Energy Droughts verlängern. Damit ist es das modellbasierte Gegenstück zu unserem ρ = 0,71.
- Den Beitrag der Wasserkraft während der Ereignisse quantifiziert es nicht.
- 2022 kommt nur in der Einleitung vor, mit einem Rückgang der Wasserkraft in ES und IT um etwa 40 % aus Sekundärquellen (S. 1474).
- Zu F1: keine ENS. Zu F2: kein Defizitvolumen. Zu F3: Es nutzt begrenzte Voraussicht, vergleicht sie aber nicht mit Perfect Foresight.

**Offen, laut Autoren (S. 1480).**
- nur ein Klimamodell, ohne Bias-Korrektur;
- kein Netz;
- keine menschliche Reaktion auf Dürre im Speichermanagement;
- schlechte Wiedergabe der Schweizer Wasserkraft.
Die Ergebnisse verstehen die Autoren als „exploration“.

## 2. Ek Fälth et al. 2025, Renewable and Sustainable Energy Reviews

**Daten.**
- Vertrauliche Betreiberdaten 2016–2020 (Erzeugung, Pegel, Durchfluss, Überlauf; ca. 240 Speicher und Kraftwerke), Zuflüsse und Nord-Pool-Preise (S. 3).
- Nur Schweden: neun Flüsse, 15,13 von 16,40 GW installierter Leistung (S. 3, Tab. 1).
- Historische Einsatzdaten halten die Autoren für „insufficient“, weil nie lange hohe Leistung gefragt war (S. 2).

**Methode.**
- Die Energy Drought wird als Preisperiode simuliert: 1–3 Wochen mit konstant 5000 SEK/MWh in historischen Preisreihen (S. 3).
- Das Hydromodell bildet Kaskaden, Fließzeiten, einzelne Turbinen, Wirkungsgradkurven, Fallhöhe und Umweltauflagen ab. Neu sind die Durchflussgrenzen (S. 2–4).
- Drei Regulierungsszenarien und über 5000 Läufe (S. 4–5).
- Perfect Foresight über ein Jahr (S. 3, S. 7).
- Kein Systemmodell, keine ENS (S. 9).

**Ergebnisse.**
- Gehaltene Leistung 77–96 % der installierten Leistung für eine Woche, die höheren Werte im Frühjahr. Die Spanne entspricht etwa 3 GW, rund 20 % der mittleren Last in Schweden (Abstract, S. 1).
- Im Ergebnisteil 67–96 % über 1–3 Wochen: im Mittel 84 % für 1 Woche und 78 % für 3 Wochen (S. 6). Abstract und Ergebnisteil weichen also leicht voneinander ab.
- Hauptbegrenzung sind Durchflussgrenzen an Engpässen. Ohne sie wären über 95 % möglich (S. 7).
- Von November bis März sinkt die Dauerleistung, weil die Speicher vor der Schneeschmelze abgesenkt sind, mit weniger Volumen und weniger Fallhöhe. Das fällt in die Hauptsaison der Energy Droughts (S. 7, S. 9).
- Energiesystemmodelle nähmen oft 100 % Dauerleistung an, solange Wasser im Speicher ist. Damit überschätzten sie die Resilienz (S. 9–10).
- Mit historischen Daten parametrisierte Modelle unterschätzten dagegen die Flexibilität (S. 9).

**Bezug zu uns.**
- Das Paper stützt unsere Einschränkung, dass beobachteter Einsatz nicht gleich physischer Fähigkeit ist, mit einem konkreten Argument: Historisch fehlten die Anreize für hohe Dauerleistung (S. 9).
- Die Winterschwäche passt zur Füllstandsabhängigkeit, ist dort aber als Fähigkeit modelliert, nicht als Einsatz beobachtet.
- Zu F3 nur qualitativ: Perfect Foresight „somewhat over-estimates“ (S. 7).
- F1 und F2 behandelt es nicht. Europa und 2022 kommen nicht vor.

**Offen (S. 6–9).**
- keine Ausfälle, kein Eis;
- vereinfachte Genehmigungen;
- kein Stromverbund und keine europaweit gleichzeitigen Ereignisse;
- keine Einbindung in ein Systemmodell.

## 3. Kittel & Schill (drei Arbeiten)

### 3a. Measuring the Dunkelflaute (2024), Environmental Research: Energy

Reines Methodenpapier ohne eigene Daten (S. 15).

**Methode und Kritik.**
- Run-Theorie mit Fixschwelle (CBT) überschätzt die Zahl der Ereignisse und unterschätzt Dauer und Defizit (S. 6, 8).
- Feste gleitende Mittelungsfenster (FMBT) sind „arbitrary“ und „should be avoided“ (S. 8, 14). Bei Residuallast unterstellt das Mitteln bereits einen Ausgleich, etwa durch Speicher (S. 12).
- Pooling naher Ereignisse wird ausdrücklich gefordert (S. 14).
- Für Residuallast soll die Schwelle die Nulllinie sein; Perzentilschwellen seien aus Systemsicht „counter-intuitive“ (S. 11).
- Empfohlen wird für Residuallast der Sequent-Peak-Algorithmus (SPA bzw. SPAadj mit Speicherwirkungsgrad). Er liefert das Defizit direkt als Energiebedarf aus Langzeitspeicher, allerdings ohne Leistungsgrenzen des Speichers (S. 8, 11–13).

**Bezug zu uns.**
- Liefert die Methode für F2.
- Kritisiert direkt zwei Bausteine unserer Ereignisdefinition: das 7-Tage-Mittel und die Perzentilschwelle.
- Wasserkraft kommt nur in der Literaturübersicht vor.

### 3b. Multi-threshold time series analysis (2026), Communications Earth & Environment

**Daten und Methode.**
- PECD 2021.3, 38 Wetterjahre (1982–2019), 34 Länder, Kapazitätsmix TYNDP 2050 (S. 2, 14).
- Variable gleitende Mittel (VMBT) über Schwellen von 0,10 bis 1,00 des Langzeitmittels.
- „Drought mass“ über die Schwellen 0,10 bis 0,75, kalibriert auf die Entladephasen des Langzeitspeichers in einem stilisierten Modell mit zweijährigem Horizont (S. 13–14).
- Wasserkraft und Speicherzyklen sind „not in the focus“ (S. 12).

**Ergebnisse.**
- Das Portfolio senkt die maximale Dürredauer um 47–64 % gegenüber einzelnen Technologien (S. 2, 7).
- Extremereignis der Kupferplatte: Winter 1996/97, 55 Tage (S. 7, 9).
- Die Rangfolge der Jahre hängt von der Schwelle ab, deshalb seien Analysen mit nur einer Schwelle „incomplete“ (S. 2, 7, 10).

**Bezug zu uns.** Ein Argument für eine Robustheitsprüfung über mehrere Schwellen. Zu F1–F3 und zur Wasserkraft nichts.

### 3c. Long-duration electricity storage needs (Kittel, Roth & Schill 2026), Nature Communications

**Daten und Methode.**
- PECD 2021.3, 35 Wetterjahre (1982–2016), 33 Länder.
- Hydro-Zufluss sowie Leistung und Energiekapazität der Wasserkraft aus ERAA 2021 (S. 15).
- DIETER: Ausbau und Einsatz, stündlich, je Wetterjahr von Sommer zu Sommer, „under perfect foresight“ (S. 13). Vier Netzszenarien (S. 14).
- Dürren über VMBT und drought mass, im Winter Oktober bis März (S. 13).
- Wörtlich: „we do not account for hydropower droughts, neither in the time series analysis nor in the capacity expansion model“ (S. 13).

**Ergebnisse (S. 5, Abb. 4).**
- Bedarf an Langzeitspeicher (Median, in Klammern Maximum): 232 (378) TWh als Inseln, 206 (385) TWh mit TYNDP-Stromnetz, 170 (351) TWh mit Strom- und H₂-Netz, 91 (159) TWh als Kupferplatte.
- Maximum stets im Wetterjahr 1996/97.
- Speicher- und Pumpspeicherwasserkraft ersetzen in Spanien und in der Kupferplatte zum Teil Langzeitspeicher (S. 4).

**Bezug zu uns.**
- **F1:** Die Autoren halten es für unwahrscheinlich, dass Hydro-Dürren die Ergebnisse qualitativ ändern. Begründung: Es seien wenige Länder betroffen und der Wasserkraftanteil sei begrenzt (S. 13). Eine Analyse dazu gibt es nicht, und sie nennen das ausdrücklich als künftige Forschung. Das ist eine prüfbare Annahme.
- Unser Befund (16 % der zusätzlichen Residuallast, 3–4 GW Verlust bei niedrigem Füllstand) ist ein erstes empirisches Gegenargument gegen „begrenzt“. Er ersetzt aber keine Modellprüfung.
- **F2:** Es gibt Speicherbedarf, aber bei festem Hydro-Input.
- **F3:** Unter begrenzter Voraussicht würde vorsichtiger bevorratet, und der Bedarf könnte höher liegen. Die Ergebnisse seien „benchmark solutions“, imperfekte Voraussicht künftige Forschung (S. 12–13). Gestützt wird das nur auf einen Preprint, Schmidt et al. 2025.

## 4. Raynaud et al. 2018, Renewable Energy

**Daten.**
- Gerasterte Pseudo-Beobachtungen 1983–2012: ECAD, SARAH, Wind aus WRF/ERA-Interim, unregulierter Abfluss aus einem hydrologischen Modell.
- 12 Regionen von je etwa 40.000 km², täglich.
- ENTSO-E nur zur Kalibrierung der Lastfunktion (S. 579–580).

**Methode.**
- Energy Production Drought: Erzeugung unter dem 0,2- oder 0,5-Fachen des Mittels.
- Energy Supply Drought: Last minus Erzeugung über dem 0,5- oder 0,8-Fachen der mittleren Last (S. 580–581).
- Feste Schwellen, keine Mindestdauer, kein Pooling.
- **Nur Laufwasser.** Speicherwasserkraft wird nur in der Einleitung erwähnt (S. 578, 580).
- 100-%-VRE-Szenario mit autarken Regionen. Generischer, verlustfreier Speicher mit 1, 7, 30 und 90 Tagen mittlerer Last (S. 585).

**Ergebnisse.**
- Hydro-Dürren sind selten (weniger als 5 pro Jahr), aber lang, in NO und Andalusien bis zu 5 Monate. Winterdürren im Schneeregime (NO, IT, FI), Sommerdürren im Süden (S. 582).
- In Gebirgs- und Skandinavienregionen fallen niedriger Winterabfluss und hohe Heizlast zusammen (S. 583–584).
- Speicher wirkt erst ab mehr als 30 Tagen mittlerer Last deutlich gegen Hydro-Dürren (S. 586).
- Ein Mix senkt die Zahl der Dürretage um den Faktor 2 bis 10 (S. 584).

**Bezug zu uns.**
- Wasserkraft erscheint hier nur als Quelle von Dürren (Laufwasser), nicht als steuerbarer Puffer.
- Für F2 gibt es eine frühe, generische Speicherabschätzung. F1 und F3 kommen nicht vor.
- Gut zitierbar als Beleg dafür, dass ältere Arbeiten Speicherwasserkraft ausklammern. So zitieren es auch van der Most et al. (Ref. 21).

## 5. ENTSO-E, ERAA 2025, Annex 2 (Methodik)

**Klimajahre.**
- 36 Wetterszenarien aus 3 Klimamodellen (CMCC-CM2-SR5, EC-Earth3, MPI-ESM1-2-HR) mit je 12 aufeinanderfolgenden Projektionsjahren, SSP2-4.5, aus PECD 4.2. Historische Jahre werden nicht verwendet (§12.3, S. 87–90).
- Last, Wind, PV und Hydro stammen jeweils aus demselben Wetterszenario (§11.1, S. 59).
- Die Hydro-Zuflüsse kommen aus statistischen Random-Forest-Modellen. Sie werden mit beobachteter Erzeugung bzw. beobachteten Zuflüssen der ENTSO-E Transparency Platform trainiert und gelten deshalb nur auf Länderebene (S. 89).

**Wasserkraft.**
- Fünf Kategorien: Laufwasser, Pondage, Speicher, offener und geschlossener Pumpspeicher.
- Wöchentliche Energiegrenzen aus historischen Profilen.
- Zwei Sätze von Füllstandstrajektorien: historische Min/Max und technische Grenzen. Sie gelten als weiche Nebenbedingungen mit Strafkosten unter dem VoLL, sodass Wasserkraft in Knappheit vor der Trajektorie Vorrang hat (§2.1.4, S. 14–16).
- Anfangsfüllstand je Wetterszenario von den Übertragungsnetzbetreibern. Rückfallregel für den Endfüllstand ist der Anfangsfüllstand des Folgeszenarios (§6.1, S. 34).
- Im Adequacy-Modell keine Wasserwerte: Speicher sind eine Ressource ohne Kosten (§6, S. 33). Wasserwerte aus stochastischer dynamischer Programmierung gibt es nur für die nordische Flow-Based-Domäne (§4.3, S. 30).

**Foresight.**
- Ausdrücklich perfekt: „This also implies a perfect allocation of storage capacities (e.g. hydro storage) within the year“ (§1.3 Nr. 2, S. 7).
- Zweistufig: Eine Vorab-Optimierung über das Jahr legt tägliche Speicherziele fest, danach folgt der stündliche Einsatz in Tagesblöcken (§6, §11.5).
- Unsicherheit nur über das Ensemble aus Wetterszenarien und Ausfallstichproben.
- ENTSO-E nennt die Wasserkraftmodellierung und das Fehlen extremer historischer Wetterszenarien als Faktoren mit „significant impact“ auf die Indikatoren (§11.6, S. 66). Eine Grenze der perfekten Voraussicht beim Speicherbetrieb benennt das Dokument nicht.

**Bezug zu uns.**
- **F3:** ERAA ist der offizielle Referenzfall für Perfect Foresight im Speicherbetrieb. Die Frage, wie stark das die Dürrefolgen unterschätzt, zielt damit genau auf die europäische Adequacy-Praxis.
- **F1:** ENS wird berechnet, aber ohne gezielte Analyse von Dürrejahren.
- Mehrjährige Speicherdefizite wie bei van der Most (bis zu drei Jahre) kann die Struktur aus unabhängigen Jahren mit Endfüllstand-Rückfallregel nicht explizit abbilden. Das ist unsere Schlussfolgerung, ENTSO-E sagt es nicht selbst.
- Unsere Transparency-Daten sind dieselbe Quelle, mit der ERAA die Zuflussmodelle trainiert. Ein Abgleich der ERAA-Klimajahre mit dem beobachteten Jahr 2022 wäre daher naheliegend.

## 6. Franzmann et al. 2026, Cell Reports Sustainability

**Daten und Methode.**
- ETHOS-Optimierung (Ausbau und Betrieb gemeinsam), 250 Regionen, Zieljahr 2050, ERA5 mit 20 Wetterjahren, stündlich.
- Lastverlust wird über sektorale VoLL-Werte in die Zielfunktion eingepreist (S. 2, 8–9).
- **Wasserkraft ist nicht modelliert.** Erzeuger sind nur Onshore-Wind, PV, Geothermie und CSP (Abb. 7, S. 8; Supplement Tab. S1). Wasserkraft wird nur in einem Satz der Einleitung erwähnt (S. 1).
- Foresight nicht im Text.

**Ergebnisse.**
- Mittlerer Lastverlust 0,03 % der Last (0–0,54 %), etwa 2,6 h pro Jahr (S. 3, Tab. 1).
- Ursache sind mehrtägige Windflauten bis 7 Tage. Begrenzend ist die Rückverstromungsleistung, nicht die gespeicherte Energie (S. 5).
- Volle Stabilität ist mit +0,17 % Kosten erreichbar (S. 5).

**Bezug zu uns.** Nur als Kontext für ENS in einem vollständig erneuerbaren System. Zu F1–F3 trägt das Paper nichts bei. Dass Wasserkraft ganz fehlt, ist selbst ein Beleg für die Lücke, die wir adressieren.

## Synthese

### Welche unserer Aussagen sind neu?

| Aussage | Einordnung | Begründung |
|---|---|---|
| Speicher- und Pumpspeicherwasserkraft decken 16,4 % der zusätzlichen Residuallast in 33 europäischen Ereignissen (+8,2 GW, ähnlich Kernkraft) | **neu** | Keine der Arbeiten quantifiziert den Wasserkraftbeitrag in Ereignissen aus Beobachtungen. Auch Modelle berichten diesen Anteil nicht europaweit. |
| Bei niedrigem Füllstand 3–4 GW weniger Wasserkraft bei gleicher Residuallast; ρ = 0,71 zwischen Speicheranomalie und Wasserkraftanteil | **neu als Beobachtung, Mechanismus bekannt** | Modellbelege bei van der Most (Risikoverhältnisse 3,6–4,4, S. 1478) und Ek Fälth (Winterschwäche, S. 7). Unser Befund ist die empirische Bestätigung auf europäischer Ebene. |
| Alle Ereignisse liegen im Winterhalbjahr | **bestätigt Bekanntes** | van der Most S. 1476; Kittel et al. 2026 werten Okt–März aus; Ek Fälth S. 9 |
| 2022: Speicher im Mittel −10,1 TWh unter normal, Wasserkraft −37 TWh gegenüber 2015–2021 | **teilweise bekannt** | Den Einbruch in ES/IT erwähnen van der Most (S. 1474) aus Sekundärquellen. Die europäische Quantifizierung ist neu, als Fallbeispiel aber kein Hauptbeitrag. |
| Beobachteter Einsatz ist nicht gleich physischer Verfügbarkeit | **durch Literatur gestützt** | Ek Fälth S. 9: Historische Daten unterschätzen die Flexibilität, weil Anreize fehlten. |

### Welche Forschungsfragen sind schon beantwortet?

- **F1 (hydrologische Dürre als ENS-Problem): nicht beantwortet.**
  - Die Modelle mit ENS haben entweder keine Wasserkraft (Franzmann) oder keine Hydro-Dürren (Kittel et al. 2026, S. 13).
  - ERAA wertet Dürrejahre nicht gezielt aus.
  - van der Most hat Dürren, aber keine ENS.
  - **Höchste Neuheit.**
- **F2 (Speicherbedarf bei gleichzeitiger Knappheit): teilweise vorbereitet.**
  - Methode: SPA (Kittel & Schill 2024).
  - Bedarf ohne Wasser: Kittel et al. 2026.
  - Generischer Speicher für Laufwasser-Dürren: Raynaud, ab 30 Tagen mittlerer Last wirksam.
  - Neu ist nur die Kopplung mit Zuflussvariabilität. **Mittlere Neuheit.**
- **F3 (Perfect Foresight): in den gelesenen Arbeiten nicht quantifiziert,** aber von Kittel et al. 2026, Ek Fälth et al. 2025 und implizit von ERAA als Schwäche benannt.
  - Relevanz klar belegt.
  - Neuheit **voraussichtlich hoch**, aber noch nicht gesichert: Es gibt eine eigene Literatur zu stochastischer Speicherbewirtschaftung und Wasserwerten, die hier nicht geprüft wurde. ERAA nutzt Wasserwerte selbst im nordischen Teil, und ERAA (Fn. 31) verweist auf Gonzato, Bruninx & Delarue.

### Methodische Hinweise aus der Literatur

Unsere Ereignisdefinition (centriertes 7-Tage-Mittel, jährliches 90. Perzentil, Pooling ≤ 2 Tage, Mindestdauer 3 Tage) wird Gutachter mit Kenntnis von Kittel & Schill (2024) beschäftigen:

- **Pooling ist im Sinne der Autoren** (S. 14).
- **Das feste 7-Tage-Fenster** entspricht ihrem FMBT, das sie als willkürlich ablehnen (S. 8, 14).
- **Die Perzentilschwelle auf der Residuallast** nennen sie „counter-intuitive“ und empfehlen die Nulllinie (S. 11). Für das heutige System greift die Nulllinie nicht, weil die europäische Residuallast weit über null liegt (266–316 GW im Tagesmittel). Unsere Ereignisse messen relative Anspannung, keine Unterdeckung. Diese Begründung sollte im Methodenteil stehen. Otero et al. (2022) nutzen ebenfalls das 90. Perzentil der Residuallast; so zitieren es Kittel & Schill 2024 (Ref. 45).
- **Die jährlich neu gesetzte Schwelle** (wegen des Ausbaus) erzeugt per Konstruktion Ereignisse in jedem Jahr. Die gelesenen Arbeiten diskutieren das nicht.

**Empfehlung: eine kurze Robustheitsprüfung** über die Fensterlänge (1, 3, 7 Tage) und die Schwelle (80., 90., 95. Perzentil). Das entspricht dem Mehrschwellen-Argument von Kittel & Schill 2026. Für den Modellteil (F2) sollte SPA nach Kittel & Schill 2024 verwendet werden.

### Empfehlung zur Formulierung des Neuheitsbeitrags

Der empirische Teil trägt die Neuheit allein, aber nur als **Beobachtung**. Der Modellteil sollte gezielt die Lücke schließen, die Kittel et al. 2026 und ERAA offen lassen. Brás et al. 2023 ist inzwischen im Volltext geprüft (Abschnitt unten) und steht dem empirischen Neuheitsanspruch nicht entgegen. Vor „erstmals“ sollten trotzdem die übrigen unten genannten Arbeiten geprüft sein.

Formulierungsvorschlag (deutsch):
> Wir zeigen auf Basis beobachteter Daten für 26 europäische Länder (2015–2025), dass Speicher- und Pumpspeicherwasserkraft in Phasen hoher Residuallast einen Puffer in der Größenordnung der Kernkraft bilden und dass dieser Puffer bei niedrigen Speicherständen messbar kleiner ist. Modellstudien zu Speicherbedarf und Versorgungssicherheit klammern hydrologische Dürren bislang aus oder unterstellen perfekte Voraussicht im Speicherbetrieb. Wir prüfen deshalb in einem Dispatch-Modell, ab welchem Wasserdefizit Energy Not Served auftritt und wie stark Perfect Foresight dieses Risiko unterschätzt.

Vorschlag (englisch, für Abstract oder Einleitung):
> Using observed data for 26 European countries (2015–2025), we show that reservoir and pumped-storage hydropower supplies a buffer comparable to nuclear power during high-residual-load events, and that this buffer shrinks measurably when reservoirs are low. Model-based assessments of storage needs and resource adequacy either exclude hydrological droughts or assume perfect foresight in reservoir operation. We therefore test in a dispatch model at which water deficit energy not served emerges and how much perfect foresight underestimates this risk.

Für die Positionierung:
- van der Most et al. 2024: Mechanismus im Modell, fünf Länder, ohne ENS.
- Ek Fälth et al. 2025: physische Fähigkeit, ein Land, ohne Systemmodell.
- Kittel et al. 2026: Speicherbedarf ohne Hydro-Dürren, Perfect Foresight.
- ERAA: Perfect Foresight als Praxis.

Unser Paper verbindet Beobachtung mit einem Test genau dieser Annahmen.

## Nachtrag: Brás et al. 2023, Renewable and Sustainable Energy Reviews (im Volltext geprüft)

Brás, T. A., Simoes, S. G., Amorim, F. & Fortes, P. (2023). How much extreme weather events have affected European power generation in the past three decades? *Renewable and Sustainable Energy Reviews* 183, 113494. https://doi.org/10.1016/j.rser.2023.113494

- **Daten:** beobachtet, aber **jährlich**: Kapazitätsfaktoren je Land und Technologie aus EUROSTAT (Jahreserzeugung durch installierte Leistung), EU-27 plus UK und NO, 1990–2019 (S. 2–3, §2.1).
- **Ereignisse:** Katastrophen aus der Datenbank EM-DAT (Dürren, Hitzewellen, Fluten, Stürme, Kältewellen), definiert über menschliche oder wirtschaftliche Schäden, nicht über Residuallast (S. 2–3).
- **Methode:** Kompositanalyse über 7-Jahres-Fenster um Ereignisjahre, Bootstrap (S. 3, §2.2).
- **Ergebnis zur Wasserkraft:** In Dürre- und Hitzejahren sinkt der europäische Wasserkraft-Kapazitätsfaktor um 6,5 %, der fossile steigt um 2,3 % (Abstract, S. 1).
- **Bezug zu uns:** Das ist die einzige gefundene beobachtungsbasierte Europa-Arbeit. Sie misst aber den Jahreseffekt von Wetterkatastrophen auf die Erzeugung, nicht den Beitrag der Wasserkraft in Phasen hoher Residuallast und nicht die Rolle des Speicherstands. Unser Befund auf Ereignis- und Tagesebene bleibt neu. Brás et al. sind als Beleg zu zitieren, dass Dürrejahre die Wasserkrafterzeugung beobachtbar senken.

## Weitere eng verwandte Arbeiten (aus den Literaturverzeichnissen, nicht gelesen)

Die folgenden Arbeiten werden in den gelesenen Papern zitiert. Was hier über sie steht, stammt nur aus dem zitierenden Paper. Vor einer Neuheitsaussage sollten sie im Volltext geprüft werden; die ersten beiden haben Vorrang.

- **van Vliet, M. T. H., Sheffield, J., Wiberg, D. & Wood, E. F. (2016).** Impacts of recent drought and warm years on water resources and electricity supply worldwide. *Environmental Research Letters* 11, 124021. Von van der Most (Ref. 12) und Raynaud (Ref. 17) zitiert. In Zotero vorhanden.
- **Schmidt, F., Roth, A. & Schill, W.-P. (2025).** A mix of long-duration hydrogen and thermal storage enables large-scale electrified heating in a renewable European energy system. Preprint, arXiv, doi:10.48550/arXiv.2505.21516. Von Kittel et al. 2026 (Ref. 106) für vorsichtigeren Speicherbetrieb unter begrenzter Voraussicht zitiert. Relevant für F3, aber nur als Preprint; eine publizierte Fassung müsste gesucht werden.
- **Gonzato, S., Bruninx, K. & Delarue, E.:** The effect of short term storage operation on resource adequacy. Im ERAA-Annex (Fn. 31) ohne vollständige Angaben zitiert. Relevant für F3.
- **Otero, N., Martius, O., Allen, S., Bloomfield, H. & Schaefli, B. (2022).** A copula-based assessment of renewable energy droughts across Europe. *Renewable Energy* 201, 667–677. doi:10.1016/j.renene.2022.10.091. Residuallast über dem 90. Perzentil, also unser Schwellentyp. In Zotero vorhanden.
- **Gøtske, E. K., Andresen, G. B., Neumann, F. & Victoria, M. (2024).** Designing a sector-coupled European energy system robust to 60 years of historical weather data. *Nature Communications* 15, 10680. doi:10.1038/s41467-024-54853-3. Von Franzmann et al. und Kittel et al. 2026 zitiert. In Zotero vorhanden.
- **Grochowicz, A., Bloomfield, H. C. & Victoria, M. (2026).** Resilience metrics to guide back-up investments in the power system during extreme weather. *Nature Sustainability*. doi:10.1038/s41893-026-01897-6. Laut Franzmann et al. 80 Wetterjahre mit Ex-post-Dispatch und EENS.
- **van Duinen, B., van der Most, L., Baatsen, M. & van der Wiel, K. (2025).** Meteorological drivers of co-occurring renewable energy droughts in Europe. *Renewable and Sustainable Energy Reviews* 223, 115993. Von Kittel & Schill 2026 zitiert.
- **Biewald, B., Cozian, B., Dubus, L., Zappa, W. & Stoop, L. P. (2025).** Evaluation of „dunkelflaute“ event detection methods considering grid operators' needs. *Environmental Research: Energy* 2, 025007. Ereigniserkennung aus Sicht der Netzbetreiber. In Zotero vorhanden.
- **Ruhnau, O. & Qvist, S. (2022).** Storage requirements in a 100% renewable electricity system: extreme events and inter-annual variability. *Environmental Research Letters* 17, 044018. doi:10.1088/1748-9326/ac4dc8. Speicherbedarf aus Residuallast-Ereignissen (F2).
- **François, B., Puspitarini, H., Volpi, E. & Borga, M. (2022).** Statistical analysis of electricity supply deficits from renewable energy sources across an Alpine transect. *Renewable Energy* 201, 1200–1212. Defizite aus Laufwasser und PV im Alpenraum.
- **Ek Fälth, H., Mattsson, N., Reichenberg, L. & Hedenus, F. (2023).** Trade-offs between aggregated and turbine-level representations of hydropower in optimization models. *Renewable and Sustainable Energy Reviews* 183, 113406. Grundlage des Hydromodells von Ek Fälth et al. 2025.
- **van der Most, L. et al. (2022).** Extreme events in the European renewable power system: validation of a modeling framework to estimate renewable electricity production and demand from meteorological data. *Renewable and Sustainable Energy Reviews* 170, 112987. Details des Dispatch-Modells von van der Most et al. 2024. In Zotero vorhanden.

## Quellenlage

- **Gelesen:** alle sechs Arbeiten bzw. Gruppen im Volltext, bei Kittel & Schill alle drei Arbeiten, bei Franzmann zusätzlich das Supplement.
- **Ek Fälth et al. 2025** fehlte in Zotero. Die publizierte Fassung (Open Access, CC BY) stammt aus dem Chalmers-Repositorium und ist jetzt in der Zotero-Sammlung „Dunkelflaute“.
- **Zotero-Fehler:** Beim Eintrag Raynaud et al. 2018 enthält ein Anhang (Ordner `4QQQN3YQ`) in Wahrheit die PDF von van der Most et al. 2024. Die richtige Datei liegt in `E4WE4LS2`. Den falschen Anhang sollte man in Zotero entfernen.
- **Nicht vorliegend, für diesen Abgleich nicht nötig:**
  - Supplements von van der Most et al. 2024 (u. a. Dispatch-Validierung, Suppl. Fig. 9), Kittel et al. 2026 (VoLL-Sensitivität), Kittel & Schill 2024 und 2026, Raynaud et al. 2018, Ek Fälth et al. 2025 (Abb. A.1–A.6);
  - ERAA 2025 Annex 1 (Auswahl der Wetterszenarien) und die PECD-Hydro-Dokumentation.
  Wenn F3 vertieft wird, sollten die PECD-Hydro-Dokumentation und die VoLL-Sensitivität aus dem Supplement von Kittel et al. 2026 beschafft werden.
- Hier unbelegt sind nur die Aussagen über die nicht gelesenen Arbeiten im vorigen Abschnitt; sie sind dort als solche gekennzeichnet.

## Referenzen

- Ek Fälth, H., Hedenus, F., Reichenberg, L. & Mattsson, N. (2025). Through energy droughts: Hydropower's ability to sustain a high output. *Renewable and Sustainable Energy Reviews* 214, 115519. https://doi.org/10.1016/j.rser.2025.115519
- ENTSO-E (2026). European Resource Adequacy Assessment 2025 Edition, Annex 2 – Methodology (ENTSO-E's proposal for ACER's approval; Annex Ic to ACER Decision 06/2026). https://www.acer.europa.eu/sites/default/files/documents/Individual%20Decisions_annex/ACER-Decision-06-2026-ERAA-2025-Annex-Ic-Methodology.pdf
- Franzmann, D., Ludwig, N., Linßen, J., Stolten, D. & Heinrichs, H. (2026). Assessing the reliability of a fully renewable European energy system. *Cell Reports Sustainability* 3, 100872. https://doi.org/10.1016/j.crsus.2026.100872
- Kittel, M. & Schill, W.-P. (2024). Measuring the Dunkelflaute: how (not) to analyze variable renewable energy shortage. *Environmental Research: Energy* 1(3), 035007. https://doi.org/10.1088/2753-3751/ad6dfc
- Kittel, M. & Schill, W.-P. (2026). Multi-threshold time series analysis enables characterization of variable renewable energy droughts in Europe. *Communications Earth & Environment* 7, 242. https://doi.org/10.1038/s43247-026-03251-2
- Kittel, M., Roth, A. & Schill, W.-P. (2026). Long-duration electricity storage needs for coping with Dunkelflaute events in Europe. *Nature Communications* 17, 4210. https://doi.org/10.1038/s41467-026-72681-5
- Raynaud, D., Hingray, B., François, B. & Creutin, J. D. (2018). Energy droughts from variable renewable energy sources in European climates. *Renewable Energy* 125, 578–589. https://doi.org/10.1016/j.renene.2018.02.130
- van der Most, L., van der Wiel, K., Benders, R. M. J., Gerbens-Leenes, P. W. & Bintanja, R. (2024). Temporally compounding energy droughts in European electricity systems with hydropower. *Nature Energy* 9, 1474–1484. https://doi.org/10.1038/s41560-024-01640-5
