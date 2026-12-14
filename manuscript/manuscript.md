# Hydropower buffers European energy droughts, but grid limits and reservoir operation set the risk

*First full draft, 14 December 2026. Target: Joule, research article. Numbers trace to the files
listed in `manuscript/outline.md`; open points for the co-authors are at the end.*

**Authors:** [author list, affiliations and lead contact to be completed]

## Summary

Winter periods of low wind and solar output, called energy droughts, drive the storage and
backup needs of Europe's future power system. Reservoir hydropower is the largest existing store,
but its own drought risk is usually left out. In observed data for 26
European countries (2015–2025), reservoir and pumped-storage hydropower covered 16% of the
additional residual load during 33 energy droughts, as much as nuclear power, and less when
reservoirs were low. In scenarios for 2030–2050, hydropower removes most of the seasonal storage
need, and with 30% less inflow the rest stays far below reservoir capacity. In a dispatch model of 2040 with six severe historical winters,
inflow deficits within the observed range raise unserved energy by at most 10%; transmission
limits, not water, cause the shortfalls. The larger risk lies in operation: planning one day ahead
raises unserved energy by 5%–167%, planning three days ahead removes most of it.

**Keywords:** energy drought, Dunkelflaute, hydropower, reservoir operation, hydrological drought,
resource adequacy, long-duration storage, perfect foresight, ENTSO-E, Europe

## Context & scale

Europe plans to run its power system mostly on wind and solar power. In winter, both can stay low
for days or weeks while demand for heating is high. Planners therefore ask how much storage,
backup capacity and transmission such "energy droughts" require. The largest store Europe already
has is the water in the hydropower reservoirs of the Alps, Scandinavia and Iberia. Reservoirs,
however, depend on rain and snow, and dry years such as 2022 leave less water in them.

Observed data show that reservoir and pumped-storage hydropower covered about one sixth of the
extra demand left after wind and solar during energy droughts in 2015–2025, about as much as
nuclear power, and less when reservoirs were low. In future systems, hydropower removes most of
the seasonal storage need, and even with 30% less water the rest stays well within what the
reservoirs can hold.
Within droughts of the size observed so far, shortfalls in a model of the 2040 system come from
limited transmission between countries, not from missing water. The larger risk is how reservoirs
are operated. Operators who plan only one day ahead use water too early and lack it in later cold
spells. Planning three days ahead avoids most of this, except in a very long cold winter such as
1962/63. For policy, this means that adequacy assessments should test how storage is operated, not
only how much storage exists, and that transmission toward hydropower regions protects against
both wind lulls and dry years. Hydrogen storage, on which future systems will rely, needs
operating rules that look ahead at least as far as those for hydropower.

## Introduction

Europe's power system is being rebuilt around wind and solar power. Their combined output can
stay low for days to weeks in winter, when electricity demand for heating is high. Such periods of
high residual load, demand minus wind and solar generation, are called energy droughts or
Dunkelflauten.<sup>1–4</sup> They determine how much long-duration storage, firm capacity and
transmission a secure supply requires.<sup>5–7</sup>

Reservoir and pumped-storage hydropower is the largest flexible resource in this system. In the
TYNDP 2026 scenarios of the European network operators, the reservoirs and pumped-storage plants
of 33 countries hold 202–204 TWh of energy.<sup>8</sup> Unlike batteries or hydrogen stores,
however, reservoirs are filled by precipitation and snowmelt, which vary from year to year. A dry
year lowers the water available exactly when the system may need it. In 2022, European reservoir
storage was on average 10 TWh below its normal level for the week, and reservoir and
pumped-storage generation was 37 TWh below its 2015–2021 mean (this study).

Current assessments treat this hydrological risk in three ways, each with a gap. First, studies of
long-duration storage needs use fixed hydropower inflows. Kittel, Roth and Schill state that they
do not account for hydropower droughts and consider it unlikely that these would change their
results qualitatively.<sup>5</sup> Second, model studies that do include hydrology show that low
reservoir filling makes energy droughts more likely and longer. Van der Most et al. find that low
filling raises the risk of a winter event 3.6- to 4.4-fold,<sup>4</sup> and Ek Fälth et al. find
that Swedish hydropower can sustain less output from November to March, when reservoirs are drawn
down.<sup>9</sup> Neither study uses observed dispatch during events or reports unserved energy,
and the observational evidence at European scale is annual.<sup>10</sup> Third, adequacy
assessments assume a perfect allocation of hydro storage within the year,<sup>6</sup> and storage
expansion models are solved with perfect foresight and read as benchmark
solutions.<sup>5</sup> Studies of rolling planning horizons report the cost of limited foresight,
not its effect on supply.<sup>11,12</sup> Model studies that do report unserved energy in fully
renewable systems leave hydropower out.<sup>7</sup>

Here we combine observation and models in four steps. First, using ENTSO-E data for 26 countries
in 2015–2025, we measure how much reservoir and pumped-storage hydropower contributed during
observed high-residual-load events and how this depended on reservoir storage. Second, for 81
weather years and the TYNDP 2026 systems of 2030, 2040 and 2050, we compute the seasonal storage
need with and without hydropower and under reduced inflow. Third, in a zonal dispatch model of
the European system in 2040, we test at which inflow deficit unserved energy rises in six severe
historical winters. Fourth, in the same model, we replace perfect foresight in reservoir operation
by rolling planning horizons. We find that hydropower is a large buffer, that within the observed
range of droughts transmission limits matter more than water, and that the main risk lies in how
reservoirs are operated.

## Results

### Reservoir hydropower covers one sixth of the additional residual load in observed energy droughts

We identified 33 events of high European residual load in 2015–2025, with 392 event days, using
the 90th percentile of the 7-day mean residual load in each calendar year as the threshold
(Methods; data from the ENTSO-E Transparency Platform<sup>13</sup>). All events started between
October and March. On event days, residual load was on average 50 GW higher than on the other
October–March days (316 versus 265 GW). Reservoir and pumped-storage hydropower supplied 8.1 GW
more (44.4 versus 36.3 GW), that is, 16.2% of the additional residual load (Figure 1A). This is
about as much as nuclear power (7.7 GW, 15.3%); fossil plants supplied most of the rest (29.2 GW,
58.2%). On single event days, reservoir and pumped-storage output reached 61 GW, while
run-of-river output hardly changed (+0.5 GW). Norway alone supplied 3.4 GW of the additional
8.1 GW and the Alpine countries 2.4 GW.

The share does not depend on the event definition. Across 18 variants (smoothing windows of 1, 3
and 7 days; 80th, 90th and 95th percentile; yearly or fixed detrended threshold), it ranged from
15.0% to 18.9% (Table S1). It rose slightly with stricter thresholds, from about 16% at the 80th
to 18%–19% at the 95th percentile: in the rarest events, hydropower contributed more, not less.

### Low reservoirs shrink the buffer through the value of water, not through turbine capacity

The buffer depended on the water in the reservoirs. Across events, the share of residual load
covered by reservoir and pumped-storage hydropower correlated with the European reservoir storage
anomaly at the start of the event (Spearman ρ = 0.71, n = 32; ρ = 0.56–0.80 across the 18
variants). Events that started in the driest third of storage conditions had 12.7% of their
residual load covered by hydropower, events in the wettest third 15.5%. Over all winter days, at
the same European residual load, reservoir and pumped-storage output was 4.3 GW lower when
European storage was below its normal level for the week (90% interval 1.1–7.2 GW, bootstrap over
winters; Figure 1C). This is 11% of mean winter output.

The effect is not an artifact of the European sum. At the same European residual load, each of
the eight countries with large reservoir hydropower supplied less when its own reservoirs were
below normal (Table S2). The 90% interval excluded zero in six countries, the exceptions being
Sweden and Switzerland, and in all three regions. Relative to mean winter output, the effect was
largest in Iberia (−56%), where reservoirs are small and the droughts of 2017, 2022 and 2023 were
strong. In absolute terms, it was largest in the Nordic countries (−1.8 GW). Norway shows how the
buffer reaches the rest of Europe. At the same Norwegian residual load, Norwegian output did not
depend on storage (−0.08 GW), but at the same European residual load it was 0.94 GW lower. With
low reservoirs, Norway kept covering its own load and exported less.

Turbine capacity did not limit the buffer. Outside Norway, reservoir and pumped-storage plants ran
on event days at 9%–57% of their installed capacity on daily average and at 23%–67% in the peak
hour (Norway: 68% and 77%; Table S3). What limited output was the energy in the reservoirs and its
value. At the same European residual load, day-ahead prices relative to Germany were higher when
storage was below normal in seven of eight countries, by 6–26 EUR/MWh; for France, northern
Italy, Portugal and the Alpine region as a whole, the 90% interval excluded zero. Lower output at
higher relative prices is the pattern of operators holding back scarce water because its value
has risen. Hydrology thus acts on the buffer through an operating decision, which we model below.

### Hydropower removes most of the seasonal storage need, and less inflow erodes only part of it

How large is this buffer in a future system? We computed the energy that storage must deliver to
bridge deficits in residual load with the sequent-peak algorithm<sup>2</sup> for 81 weather
years (1945/46–2025/26), using hourly residual load from ERA5 weather<sup>14</sup> and the TYNDP
2026 systems of 2030, 2040 and 2050 (Methods). Firm capacity, that is nuclear, fossil and other
thermal plants and biomass at fixed availability, covers load but does not charge storage.
Hydropower enters with its natural inflow. Europe is treated as one node (copper plate).

Without hydropower, the worst weather year requires 37, 69 and 152 TWh of storage in 2030, 2040
and 2050 (Figure 2A). With normal inflow, the need falls to 5, 14 and 51 TWh, by a factor of 8,
5 and 3. Hydropower thus provides 33, 55 and 101 TWh of the seasonal buffer. To reach the same
storage need without hydropower, the systems would need 81, 105 and 106 GW more firm capacity.
The remaining need lies far below the 202–204 TWh that reservoirs and pumped-storage plants hold.
Without hydropower, the winter 1962/63, which lies outside the 1982–2016 period of earlier
work,<sup>5</sup> sets the maxima, with events of 107–145 days that end in late February 1963. With hydropower, the long events are smoothed out: in 2030 and 2040, the worst
case is a cold spell of 5 and 13 days in January 1985; in 2050, it is again 1962/63 (98 days).
As a check against observation, the same algorithm applied to the ENTSO-E data gives almost the
same storage need with the observed hydropower dispatch as with the model assumption that inflow
enters storage without loss (64 versus 69 TWh at 250 GW of firm capacity), against 308 TWh
without hydropower (Figure S2).

Reduced inflow does not change this picture on the copper plate (Figure 2B). Scaling all natural
inflows by 0.9, 0.8 and 0.7 raises the 2050 need smoothly from 51 to 61, 71 and 81 TWh, without a
threshold. For 2030 and 2040, the need rises by 1.7 and 4 TWh at 30% less inflow. Even then, it
stays far below the energy the reservoirs hold. The deficit counts only during the event, which
falls mostly in winter, when Alpine and Nordic inflows are small anyway. Expressed as firm
capacity, 30% less inflow costs a fifth to a quarter of hydropower's contribution (17–26 GW of
81–106 GW); in storage energy, it costs 30 of 101 TWh in 2050. Hydropower then still removes 83%,
74% and 47% of the need without it.

Two qualifications bound this result. Without trade, with each country as an island, the summed
need is 128, 185 and 346 TWh with hydropower and 315, 380 and 557 TWh without; much of it is an
import need of countries that cannot balance alone (Table S4). And the copper-plate figure counts
energy only: in 2050, storage would have to deliver up to 490 GW, whereas hydrogen turbines and
hydropower together have about 305 GW. Whether water deficits threaten supply therefore depends
on power and transmission limits, which the next two sections test in a dispatch model.

### Within the observed range of droughts, transmission, not water, limits adequacy

We used a zonal dispatch model of the European power system in 2040 (TYNDP 2026 National
Trends+, 50 market zones linked by net transfer capacities, built with PyPSA<sup>15,16</sup>;
Methods) with the hourly weather of six severe historical winters: 1958/59, 1962/63, 1963/64,
1965/66, 1984/85 and 1996/97. Natural inflows come from ERA5 runoff routed to the plants. We
scaled the climatological mean inflow (571 TWh per year) by 1.0, 0.85 and 0.7 and also ran each
winter with its own inflow. A factor of 0.85 lies at the edge of the observed range: the driest
of 80 hydrological years in our inflow series is 17% below the mean, and observed European
hydropower generation in 2022/23 was 11% below its 2015–2025 mean. Reservoirs start from the
observed median filling in June and must end the year at least as full.

With normal inflow, the system has 0.5–3.6 TWh of unserved energy in these winters (Table 1).
Transmission limits cause it: on a copper plate, we find none even at reduced inflow. Reducing inflow by 15% raises
unserved energy by at most 10% in all six winters (1962/63: +10%; otherwise +4% to +8%; Figure
3). On a copper plate, even 30% less inflow leads to no unserved energy in any winter, including
cold waves with 830–880 GW of system load. In most winters, all transfer capacities into the
shortage zones are fully used in 83%–97% of shortage hours (exceptions: 1963/64, 78%; 1965/66 at
normal and own inflow, 64% and 69%). At 30% less inflow, removing the reservoir rule curves of the TYNDP data
changes unserved energy by at most 4 GWh; the rule curves cost 1.5–5.1 billion EUR per year in
operation, mostly through gas, but no supply.

A threshold appears only beyond the observed range, and only in winters with long or late cold
(Figure 3). Between factors 0.85 and 0.7, unserved energy rises steeply in 1962/63, 1965/66 and
1984/85, to 65%, 51% and 49% above its level at normal inflow, and loss-of-load hours rise
2.2- to 4.5-fold. In these winters, 67%–76% of the additional shortfall occurs in Norway, Sweden
and Finland, mostly in February (1965/66: January and February). European storage never empties
(minimum 66–69 TWh), but Nordic reservoirs run low locally: in shortage hours, reservoir turbines
across Europe run at only 51%–56% of available capacity, against 76%–82% at normal inflow. Water then becomes scarce behind the grid, because
the Nordic zones cannot import enough. In the other three winters, the increase stays roughly
linear (+8% to +23% at a factor of 0.7).

When and where inflow arrives matters more than its annual sum. Each winter's own inflow gives
results close to those at normal inflow (−0.4% to +13%), even for 1965/66 with 720 TWh of inflow.
The winter 1962/63 had more inflow than the climatological mean (606 TWh) and still 13% more
unserved energy.

### The larger risk lies in how reservoirs are operated

The dispatch runs so far assume perfect foresight: the operator knows the weather and inflow of
the whole year, as European adequacy assessments assume.<sup>6</sup> We replaced this by rolling
planning horizons. Each solve covers a window of hours that are kept plus look-ahead hours, and
passes its final storage levels on to the next solve. Water left at the end of a window is valued
at the water value of a reference run planned with climatological inflow (Methods). In the main
experiment, only hydropower is myopic; hydrogen, battery and thermal stores follow their
perfect-foresight path. The benchmark is perfect foresight with the same start and end
conditions.

With a one-day horizon (24 h kept plus 24 h look-ahead), unserved energy rises by 5% to 167%
(Table 2; Figure 4A). The myopic operator uses water earlier: it enters December with 17–30 TWh
less water (1965/66: 5 TWh) and spills 15–31 TWh more. Norway and Sweden take the largest single
share of the additional shortfall (36%–70%). With a three-day horizon (72 + 72 h), the effect largely disappears. In five
of six winters, unserved energy stays within 3.3% of perfect foresight, and loss-of-load hours
rise by 0–30 h. The exception is 1962/63, the winter with the longest cold, with +20%: storage is
about 20 TWh below the perfect-foresight path on 1 December and on 1 February (Figure 4B).

The effect does not shrink steadily with the horizon, at least in the two winters we tested. A one-week horizon (168 + 168 h) with only
hydropower myopic raised unserved energy by 36% in 1962/63 and by 19% in 1965/66. This is more
than with the three-day horizon and, in 1965/66, more than with the one-day horizon (+5%). A
one-week solve fixes 168 hours at once and values the water left only once per week, at the water
value of a single hour.

Myopic hydrogen storage adds to the effect. With all stores myopic, the one-day effect is 1.6–2.2
times as large as with myopic hydropower alone in five winters (1965/66: 1.04 times), and the peak
shortfall deepens (1962/63: from 130 to 203 GW; 1996/97: from 68 to 101 GW), mainly in Great
Britain and Germany. In 1962/63, even a one-week horizon with all stores myopic raises unserved
energy by 135%, three quarters of it from hydrogen. Where the shortfall disappears, the cost does
not: with a three-day horizon, operating costs without load shedding rise by 1.6–8.9 billion EUR
(about 1%–7%), through spillage and gas; because hydrogen is held on its perfect-foresight path
in these runs, the cost figures are only roughly comparable.

Better water values do not simply replace foresight. We tested the dual values of the
perfect-foresight run itself as end-of-window values for 1962/63. The test failed: these values
are zero for Norwegian reservoirs in June, when the perfect-foresight run knows that the spring
flood will fill them. A myopic operator with these values emptied the Norwegian reservoirs in June
(from 26.6 to 4.5 TWh by 1 July, against 46.7 TWh with perfect foresight) and unserved energy rose
to 34 TWh. Dual values along one trajectory are not water values away from it.

## Discussion

Together, the results describe hydropower as a large and responsive buffer whose weak point is
not the annual water budget. In observed energy droughts, reservoir hydropower supplied as much of
the additional residual load as nuclear power. In the scenarios, it provides 33–101 TWh of the
seasonal storage need. Within the range of hydrological droughts observed so far, its value for
security of supply depends on where the water is, when it arrives and how it is operated, more
than on how much of it there is.

The observational result shows dispatch, not physical availability. ENTSO-E data cannot separate
water that was unavailable from water that operators held back. Two findings point to the latter:
turbines ran far below capacity outside Norway and, in part, Sweden, and relative prices were higher when storage was
low. This agrees with the argument that historical dispatch underestimates the flexibility of
hydropower because sustained high output was rarely needed.<sup>9</sup> Eleven years and 33
events are a short record, and Great Britain is missing from the panel because its data are
incomplete. The country results show that the effect is not confined to one region; Norway is the largest
single contributor, and its buffer reaches the rest of Europe through exports.

For studies of long-duration storage, the results support and qualify the assumption that
hydrological droughts are secondary.<sup>5</sup> On a copper plate, they are: 30% less inflow
raises the storage need by at most 30 TWh, and no unserved energy arises. But hydropower itself
is a large part of the seasonal buffer, comparable to the total storage needs reported for fully
renewable systems,<sup>5</sup> so how inflows, reservoirs and turbine capacity are represented
shapes such results. And with a realistic grid, water can become scarce behind transfer limits in
long cold winters, if inflow falls well below the observed range. Storage, transmission and
hydropower therefore need to be planned together; transmission toward the Nordic and Alpine
reservoirs protects against both wind lulls and dry years.

For adequacy assessments, the results show what the assumption of perfect allocation of hydro
storage within the year<sup>6</sup> hides. If operators plan three days ahead and value the
remaining water at climatological water values, the hidden risk is small, except in a winter like
1962/63. A longer horizon is not automatically better: a one-week horizon did worse than three
days in both winters tested. With a one-day horizon, it is large. Future systems add large hydrogen stores whose
myopic operation roughly doubles the effect and deepens the peak. Operating rules for hydrogen
storage do not yet exist in practice, and assessments that assume perfect foresight for them may
understate adequacy risk more than for hydropower. The failed test with dual values shows that
water values must depend on the storage state, as in the stochastic dynamic programming that
ENTSO-E uses for the Nordic flow-based domains,<sup>6</sup> rather than be taken from one
deterministic run. Consistent with studies that report only costs,<sup>11,12</sup> longer horizons
remove most of the supply effect but not the cost effect.

The model results have limits. They cover one system (2040), six winters and a zonal grid with net
transfer capacities; a flow-based or nodal grid could shift the location of shortfalls. The ERA5
inflows are compressed to the interannual variability of the TYNDP 2024 inflows; this weakens
single extremes, so the Alpine drought of 2022 appears as −10% instead of the observed −18.5%, and
the Iberian drought of 2021–2023 is too weak. The stress test scales all inflows uniformly,
whereas real droughts are regional. Reservoir rule curves are soft constraints at 5,000 EUR/MWh,
which over several weeks act almost as hard limits. The water values come from a reference run
with full knowledge of wind, solar and load. The sequent-peak calculation has no power or grid
limits and assumes full reservoirs at the start of each event, so it does not capture a dry summer
before the winter. The dispatch runs start from the median observed filling; a low starting level
was tested only for 1996/97, where it made no difference.

Three extensions follow. A dispatch over all 80 weather years with weather-consistent inflows
would show whether winters such as 1962/63 are the only ones where operation matters. Regional
drought scenarios, such as a dry Alpine and Iberian year with a wet Scandinavia, would test the
location effect directly. And state-dependent water-value curves, for hydropower and for hydrogen
storage, would show how much of the operating risk good operating rules can remove.

## Methods

### Observed data and event definition

We used three ENTSO-E Transparency Platform data sets,<sup>13</sup> downloaded as monthly files
from its File Library on 4 June 2026: actual generation per production type (article 16.1.B&C),
actual total load (6.1.A) and the aggregated filling of water reservoirs and hydro storage plants
(16.1.D). For the availability check, we added installed capacity per production type (14.1.A)
and day-ahead prices (12.1.D). Only country-level areas were used. The panel consists of 26
countries: the EU-27 without Cyprus, Malta (no or incomplete data) and Croatia (no country-level
data before 2019), plus Switzerland and Norway. Great Britain is excluded because its data are
incomplete from 2021 on. Gaps of up to 6 h were interpolated; an hour was used only if all 26
countries reported load and generation, which held on 3,917 of 4,013 days. Residual load is load
minus onshore wind, offshore wind and solar generation. Dispatchable hydropower is reservoir
generation plus gross pumped-storage generation. Reservoir storage is the weekly sum over the 16
countries with a complete series (AT, BG, CH, ES, FI, FR, HR, IT, LT, LV, ME, NO, PT, RO, SE, SI);
its anomaly is the difference to the 2015–2025 mean of the same ISO week.

Events follow run theory. Daily residual load was smoothed with a centred 7-day mean. The
threshold is the 90th percentile of the smoothed series in each calendar year, because the
build-out of wind and solar lowers residual load over time and a fixed threshold would place
almost all events in the early years. Events are runs of days above the threshold, merged when
separated by at most 2 days and kept when at least 3 days long. Event days are compared with the
other October–March days. Kittel and Schill advise against fixed averaging windows and percentile
thresholds for residual load and recommend zero as threshold.<sup>2</sup> European residual load
stays far above zero in today's system (on average 265 GW on non-event and 316 GW on event winter
days), so our events measure relative
tightness rather than deficits. We therefore report the results for 18 variants of the definition
(windows of 1, 3 and 7 days; 80th, 90th and 95th percentile; yearly threshold or a fixed
percentile of linearly detrended residual load; Table S1), which also follows their argument that
single-threshold analyses are incomplete.<sup>3</sup>

The same-residual-load comparison bins October–March days in 20 GW classes of European residual
load, compares mean hydropower output on days with storage below and above normal within each
class (classes with at least 15 days per group), and weights the differences by the number of
days. Intervals come from a bootstrap over whole winters (1,000 draws, seed 1), because days
within a winter are not independent. Countries and regions use their own reservoir storage
anomaly and the European events; regions are Nordic (NO and SE, storage of NO, SE and FI), Alpine
(AT, CH, FR, IT and SI) and Iberia (ES and PT). Spearman p values use the Fisher z approximation
and assume independent events, so they are indicative only. Price spreads are day-ahead prices
minus the German (DE-AT-LU, later DE-LU) price, which removes the common fuel and carbon price
level, including the gas crisis of 2022.

### Seasonal storage need

For every hour *t*, with all power quantities in MW and the storage need *K* in MWh, we compute
the net load after run-of-river *n*(*t*) = RL(*t*) − ROR(*t*), the deficit that storage must
cover *D*(*t*) = max(0, *n*(*t*) − *F*), the charging *C*(*t*) = *I*(*t*) + *η* · max(0,
−*n*(*t*)), and the sequent-peak series *K*(*t*) = max(0, *K*(*t* − 1) + *D*(*t*) − *C*(*t*))
(Equation 1). RL is residual load, ROR the run-of-river and pondage inflow limited to turbine
capacity, *I* the natural inflow into reservoirs and open-loop pumped storage, *F* the firm
capacity and *η* the efficiency of charging from wind and solar surplus. With *F* = 0, *I* = 0
and *η* = 1, Equation 1 is the sequent-peak algorithm of Kittel and Schill.<sup>2</sup> Reservoir
inflow enters storage without loss, because water in its own reservoir loses nothing. Firm
capacity covers load but does not charge storage; otherwise thermal plants could fill the store
over months. *K* starts at zero on 1 June of each hydrological year, that is, with full storage,
and the storage need is the maximum of *K* within the year. A second run carries *K* across years
to check that the annual balance closes. We use *η* = 1 in the main results and *η* = 0.4 as a
sensitivity for reconversion through hydrogen.

Hourly residual load for 33 countries and the weather years 1945–2026 comes from a data set that
combines ERA5 weather<sup>14</sup> with the wind and solar capacities and demand of TYNDP 2026
National Trends+ for 2030, 2040 and 2050<sup>8</sup> (unpublished data). Firm capacity is 0.9
times thermal plus 0.8 times biomass capacity, which gives 385, 352 and 265 GW. Hydrogen turbines,
batteries, closed-loop pumped storage and demand response are not firm, because they shift energy
rather than produce it. Normal inflow is the mean of the 30 TYNDP 2026 inflow samples of each
system year (556, 571 and 568 TWh per year after spillage); the stress test multiplies all natural
inflows by 0.9, 0.8 and 0.7 before the run-of-river limit. The copper plate sums all quantities
over the 33 countries before applying Equation 1; the island case applies it per country and sums
the national maxima.

### Dispatch model

The dispatch model is a research version of Open-TYNDP,<sup>16</sup> built on PyPSA<sup>15</sup>
and solved with MOSEK.<sup>17</sup> It represents the TYNDP 2026 National Trends+ system of 2040
with fixed capacities and no investment, hourly over a hydrological year from June to May. In the
main grid case, the alternating-current buses of each of 50 market zones are merged and the zones
are linked by their TYNDP net transfer capacities; the copper-plate case merges all zones. Load
shedding costs 10,000 EUR/MWh. Each hydropower plant has a water bus with natural inflow,
spillage, turbine, pump where present, and storage. Weekly minimum and maximum reservoir levels
and the period energy budgets for Norway, Sweden and Greece come from the TYNDP data. Following
ERAA,<sup>6</sup> these bounds are soft, with a penalty of 5,000 EUR/MWh below the cost of load
shedding; without this, dry runs are infeasible. Wind, solar and load for each weather year come
from the same data set as the residual load above.

The six winters are those that rank most often among the ten most severe events in the 2040
residual-load catalog across durations from 24 h to 1,176 h. Natural inflows were derived from
ERA5 runoff:<sup>14</sup> summed over the HydroBASINS level-8 catchments<sup>18</sup> upstream of
each plant, shifted by travel time with atlite,<sup>19</sup> aggregated per TYNDP node and plant
type, detrended, calibrated in lag and seasonal cycle against the TYNDP 2024 inflows of
1982–2007,<sup>20</sup> and scaled to the mean of the TYNDP 2026 samples for 2040. Because ERA5
inflows varied 1.45 times as much from year to year as inflows derived from observed generation,
pumping and storage change, each series' annual
anomaly was multiplied by min(1, CV<sub>TYNDP 2024</sub>/CV<sub>ERA5</sub>), where CV is the
coefficient of variation of annual sums (median factor 0.63). After this, the ratio to ENTSO-E
2015–2024 is 1.11, and weekly correlations with observed inflow are 0.50 for reservoirs and 0.70
for run-of-river (median over zones with at least 3 TWh per year). The climatological inflow gives
every year the mean hydrological year.

Reservoirs, pondage and open-loop pumped storage start on 1 June at each country's median
observed filling for that week (ENTSO-E 2015–2024, as a share of the country's highest weekly
filling, applied to the TYNDP storage capacity). They must end the year at least as full, up to
the lowest maximum level of the last week; any shortfall costs 20,000 EUR/MWh. Closed-loop pumped
storage, hydrogen stores and batteries are cyclic. Loss-of-load hours count hours with more than
1 MW of unserved energy anywhere in the system; this threshold removes numerical noise of the
interior-point solutions.

### Rolling-horizon operation

In the myopic runs, each solve covers *W* + *L* hours (whole days); the first *W* hours are kept,
and their final storage levels start the next solve. No store sees beyond its solve. Energy left
in a store at the end of a solve is credited at the price of that store's bus in a reference run
at the same hour. In a linear dispatch, this price is the dual of the storage balance, that is,
the water value. The reference run has perfect foresight, is cyclic, uses the same weather year
and the climatological inflow: the operator plans with mean inflow and then meets the actual one.
All stores start at the reference run's final level. The benchmark is a single solve over the
whole year (*W* = 8,760 h, *L* = 0) with the same start and end credit, so the comparison measures
the missing foresight and not a different boundary condition. To isolate hydropower, all other
stores (hydrogen, batteries, thermal storage of concentrated solar power) must end each solve at
least at their level in the benchmark run. Ramp limits act only within a solve, so hydrogen supply
can change at window boundaries; this does not affect hydropower. We ran *W* + *L* = 24 + 24,
72 + 72 and 168 + 168 h with each winter's own inflow. In a pilot for 1996/97 with all stores myopic,
a rule curve from the ENTSO-E weekly median instead of water values performed worse (one-day
horizon: unserved energy ×4.6 against ×2.1 with water values) and is not used further.

Further details regarding the methods can be found in the supplemental information.

## Resource availability

### Lead contact

[To be completed.]

### Materials availability

This study did not generate new materials.

### Data and code availability

The ENTSO-E data are available from the ENTSO-E Transparency Platform<sup>13</sup> and cannot be
redistributed. The analysis code for the observational part and the storage need is in the
repository `energy-drought-hydro` [archive DOI to be added]. The dispatch model and the scripts
for the hydro-drought runs are in the research version of Open-TYNDP [repository and archive DOI
to be added]. The ERA5 inflow series and the residual-load data set are [to be archived].

## Acknowledgments

[To be completed: funding, computing resources (bwUniCluster), data.]

## Author contributions

[To be completed, CRediT.]

## Declaration of interests

[To be completed.]

## Declaration of generative AI and AI-assisted technologies

[To be completed by the authors according to the Elsevier policy.]

## Supplemental information

Document S1. Tables S1–S6 and Figures S1–S4.

- Table S1. Robustness of the observed results across 18 event definitions.
- Table S2. Country and regional results: additional hydropower on event days, correlation with
  own storage, same-residual-load effect with 90% intervals.
- Table S3. Utilization of installed reservoir and pumped-storage capacity and price spreads to
  Germany at low and high storage.
- Table S4. Storage need per system year: copper plate and islands, with and without hydropower,
  inflow stress, storage losses (*η* = 0.4), and selected countries.
- Table S5. Dispatch results per winter and zone under reduced inflow and with the winter's own
  inflow; low starting level for 1996/97.
- Table S6. Rolling-horizon results per winter: unserved energy, loss-of-load hours, peak
  shortfall, storage levels, spillage and costs.
- Figure S1. Storage need against firm capacity (0–600 GW), with and without hydropower.
- Figure S2. Check of the storage-need method against observed ENTSO-E dispatch 2015–2025.
- Figure S3. Events and yearly thresholds of the observed residual load, 2015–2025.
- Figure S4. Water and hydrogen storage levels in 1996/97 with perfect foresight and rolling
  horizons.

## Figure titles and legends

**Figure 1. Reservoir hydropower covers one sixth of the additional residual load in observed
energy droughts, and less when reservoirs are low.** (A) Additional supply on event days against
the other October–March days, 26 European countries, 2015–2025. (B) Weekly energy stored in
hydropower reservoirs of 16 European countries: 2015–2025 mean and range, the dry year 2022 and
the wettest year 2020; shaded: energy-drought season. (C) Daily reservoir and pumped-storage
output on October–March days against European residual load, averaged in 20 GW bins with at
least 15 days, for days with storage above and below the normal level of the week; shaded:
typical event days (from the 25th percentile of residual load on event days). Data: ENTSO-E
Transparency Platform.

**Figure 2. Hydropower removes most of the seasonal storage need, and less inflow erodes only part of it.**
(A) Storage need in the worst of 81 weather years (bars) and median (black lines), with TYNDP 2026
firm capacity, without hydropower, with the driest TYNDP inflow sample and with normal inflow, for
Europe as a copper plate and the sum of national islands (log scale). (B) Copper-plate storage
need in the worst year against inflow scaled to 0.7–1.0 of normal, and without hydropower (open
circles); dashed line: energy stored in reservoirs and pumped storage. Sequent-peak algorithm
without storage losses.

**Figure 3. Within the observed range of droughts, unserved energy hardly responds to inflow.**
(A) Change in unserved energy against normal inflow and (B) loss-of-load hours in the zonal 2040
system against the inflow factor on the climatological mean, for six winters. Black: winters with
long or late cold. Grey area: observed range of inflow deficits. Runs without reservoir rule
curves differ by at most 4 GWh and are not shown. On a copper plate, no winter has unserved
energy at any inflow factor.

**Figure 4. Myopic reservoir operation raises unserved energy, most of all with a one-day
horizon.** (A) Change in unserved energy against perfect foresight per winter, for rolling
horizons with only hydropower myopic (blue) and with all stores myopic (orange); darker colors
mark shorter horizons. The 168 + 168 h horizon with only hydropower myopic was run for 1962/63
and 1965/66 only; bars near zero are within 3.3%. (B) Hydropower reservoir and (C) hydrogen
storage in 1962/63 with perfect foresight (black) and rolling horizons (colors as in A); the
24 + 24 h runs with only hydropower and with all stores myopic nearly coincide in (B). Vertical
lines: 1 December and 1 February.

## Tables

**Table 1. Unserved energy in the zonal 2040 system under reduced inflow.** Unserved energy in GWh
(loss-of-load hours in h, hours with more than 1 MW unserved), starting from the observed median
filling. Inflow factors apply to the climatological mean of 571 TWh per year.

| Winter | ×1.0 | ×0.85 | ×0.7 | Own inflow | ×0.7, no rule curves | Copper plate, ×0.7 |
|---|---|---|---|---|---|---|
| 1958/59 | 2,495 (351) | 2,620 (382) | 3,058 (404) | 2,511 (351) | 3,054 (404) | 0 (0) |
| 1962/63 | 2,471 (435) | 2,718 (605) | 4,087 (947) | 2,790 (467) | 4,086 (947) | 0 (0) |
| 1963/64 | 486 (94) | 524 (94) | 567 (94) | 505 (94) | 565 (94) | 0 (0) |
| 1965/66 | 3,585 (162) | 3,791 (395) | 5,403 (722) | 3,575 (181) | 5,403 (722) | 0 (0) |
| 1984/85 | 2,389 (282) | 2,476 (285) | 3,564 (800) | 2,473 (284) | 3,561 (799) | 0 (0) |
| 1996/97 | 1,914 (218) | 1,990 (223)<sup>a</sup> | 2,065 (224) | 1,907 (220) | 2,063 (224) | 0 (0) |

<sup>a</sup> Interpolated between factors 0.9 and 0.8 (1,962 and 2,016 GWh).

**Table 2. Additional unserved energy with rolling-horizon reservoir operation.** Unserved energy
with perfect foresight (PF) in GWh (loss-of-load hours), and the increase over PF in GWh (percent)
for horizons of kept plus look-ahead hours. All runs use the winter's own inflow; "hydro" means
only hydropower is myopic, "all" means all stores are myopic.

| Winter | PF | 72 + 72 h, hydro | 24 + 24 h, hydro | 168 + 168 h, hydro | 24 + 24 h, all | 168 + 168 h, all |
|---|---|---|---|---|---|---|
| 1958/59 | 2,511 (351) | +15 (+1%) | +609 (+24%) | – | +1,340 (+53%) | +25 (+1%) |
| 1962/63 | 2,790 (467) | +546 (+20%) | +4,665 (+167%) | +999 (+36%) | +9,181 (+329%) | +3,778 (+135%) |
| 1963/64 | 505 (94) | 0 (0%) | +129 (+26%) | – | +205 (+41%) | 0 (0%) |
| 1965/66 | 3,575 (181) | +13 (0%) | +182 (+5%) | +671 (+19%) | +190 (+5%) | +629 (+18%) |
| 1984/85 | 2,487 (354) | +83 (+3%) | +954 (+38%) | – | +1,607 (+65%) | +58 (+2%) |
| 1996/97 | 1,907 (220) | +27 (+1%) | +1,073 (+56%) | – | +2,176 (+114%) | +1 (0%) |

## References

1. Raynaud, D., Hingray, B., François, B., and Creutin, J.D. (2018). Energy droughts from
   variable renewable energy sources in European climates. Renew. Energy 125, 578–589.
   10.1016/j.renene.2018.02.130.
2. Kittel, M., and Schill, W.-P. (2024). Measuring the Dunkelflaute: how (not) to analyze
   variable renewable energy shortage. Environ. Res.: Energy 1, 035007.
   10.1088/2753-3751/ad6dfc.
3. Kittel, M., and Schill, W.-P. (2026). Multi-threshold time series analysis enables
   characterization of variable renewable energy droughts in Europe. Commun. Earth Environ. 7,
   242. 10.1038/s43247-026-03251-2.
4. van der Most, L., van der Wiel, K., Benders, R.M.J., Gerbens-Leenes, P.W., and Bintanja, R.
   (2024). Temporally compounding energy droughts in European electricity systems with
   hydropower. Nat. Energy 9, 1474–1484. 10.1038/s41560-024-01640-5.
5. Kittel, M., Roth, A., and Schill, W.-P. (2026). Long-duration electricity storage needs for
   coping with Dunkelflaute events in Europe. Nat. Commun. 17, 4210.
   10.1038/s41467-026-72681-5.
6. ENTSO-E (2026). European Resource Adequacy Assessment 2025 Edition, Annex 2 – Methodology
   (ENTSO-E's proposal for ACER's approval; Annex Ic to ACER Decision 06/2026).
   https://www.acer.europa.eu/sites/default/files/documents/Individual%20Decisions_annex/ACER-Decision-06-2026-ERAA-2025-Annex-Ic-Methodology.pdf.
7. Franzmann, D., Ludwig, N., Linßen, J., Stolten, D., and Heinrichs, H. (2026). Assessing the
   reliability of a fully renewable European energy system. Cell Rep. Sustain. 3, 100872.
   10.1016/j.crsus.2026.100872.
8. ENTSO-E and ENTSOG (2026). TYNDP 2026 Scenarios, National Trends+: PEMMDB 2.X, hydro inflows
   and KPI dashboard (data package of 21 August 2026). [Full reference and URL to be added.]
9. Ek Fälth, H., Hedenus, F., Reichenberg, L., and Mattsson, N. (2025). Through energy droughts:
   Hydropower's ability to sustain a high output. Renew. Sustain. Energy Rev. 214, 115519.
   10.1016/j.rser.2025.115519.
10. Brás, T.A., Simoes, S.G., Amorim, F., and Fortes, P. (2023). How much extreme weather events
    have affected European power generation in the past three decades? Renew. Sustain. Energy
    Rev. 183, 113494. 10.1016/j.rser.2023.113494.
11. Rasku, T., Miettinen, J., Rinne, E., and Kiviluoma, J. (2020). Impact of 15-day energy
    forecasts on the hydro-thermal scheduling of a future Nordic power system. Energy 192,
    116668. 10.1016/j.energy.2019.116668.
12. Cuisinier, É., Lemaire, P., Penz, B., Ruby, A., and Bourasseau, C. (2022). New rolling
    horizon optimization approaches to balance short-term and long-term decisions: An
    application to energy planning. Energy 245, 122773. 10.1016/j.energy.2021.122773.
13. ENTSO-E. ENTSO-E Transparency Platform. https://transparency.entsoe.eu/.
14. Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J.,
    Nicolas, J., Peubey, C., Radu, R., Schepers, D., et al. (2020). The ERA5 global reanalysis.
    Q. J. R. Meteorol. Soc. 146, 1999–2049. 10.1002/qj.3803.
15. Brown, T., Hörsch, J., and Schlachtberger, D. (2018). PyPSA: Python for Power System
    Analysis. J. Open Res. Softw. 6, 4. 10.5334/jors.188.
16. [Open-TYNDP: reference to be added.]
17. [MOSEK 11: software reference to be added.]
18. [HydroBASINS: reference to be added; not yet in Zotero.]
19. Hofmann, F., Hampp, J., Neumann, F., Brown, T., and Hörsch, J. (2021). atlite: A Lightweight
    Python Package for Calculating Renewable Power Potentials and Time Series. J. Open Source
    Softw. 6, 3294. 10.21105/joss.03294.
20. [TYNDP 2024 hydro inflow data (PECD): reference to be added.]

## Notes for the co-authors (remove before submission)

- **Length:** Joule's typical research article has about 4,000 words of text, 3–5 figures and
  30 references; summary at most 150 words, context & scale at most 300 words, US spelling,
  numbered references in order of first citation, methods after the discussion (author pages
  checked 14 December 2026). Candidates for the supplement if the text is too long: the
  cross-check against ENTSO-E in the storage-need section and the dual-value test.
- **Figures:** drawn by `figures_paper.py` into `figures/paper/` (Cell format, 17.4 cm wide,
  Arial); still to check by the co-authors.
- **References 8, 16, 17, 18 and 20** are placeholders: TYNDP 2026 data package, Open-TYNDP,
  MOSEK, HydroBASINS and TYNDP 2024 inflows (PECD) still have to be added from the original
  sources (HydroBASINS is not in Zotero).
- **Residual-load data set and the 2040 event catalog** are cited as unpublished data; decide
  whether to cite a companion paper.
- **Left out on purpose:** the weather-consistent inflows for the storage need (E9 in
  `docs/f2_sequent_peak.md`) were computed before the variability compression and stay out until
  rerun; the 1996/97 split "72% from water values" does not hold for 1962/63 and is dropped.
- **Before saying that the effect of limited foresight on unserved energy has not been
  quantified**, check the works listed in `docs/literatur_abgleich.md` (Gonzato, Bruninx and
  Delarue; Schmidt, Roth and Schill in its published version; Grochowicz et al.). The draft
  currently avoids this claim.
- **Winter 2025/26** (one long event from 4 January 2026, hydro share 17.0% with it) stays out of
  the main period until the Irish data gap of February 2026 is closed.
