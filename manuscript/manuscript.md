# Perfect foresight hides the supply risk of seasonal storage in European energy droughts

*Third draft, 14 December 2026 (new storyline). Target: Joule, research article. The dispatch
results (Tables 1 and 2, Figures 3 and 4) still come from the model state of 23 November 2026.
They are being recomputed on the current model for 2040 and 2050 and 12 winters, so these
numbers will change. Open points for the co-authors are at the end.*

**Authors:** [author list, affiliations and lead contact to be completed]

## Summary

Adequacy studies of Europe's future power system let storage operators know the weather of the
whole year in advance. The usual argument is that good water values make real operation almost as
good. We test this for reservoir hydropower, the largest seasonal store Europe already has. In
observed data for 26 countries (2015–2025), hydropower covered 16% of the extra residual load in
energy droughts. It covered less when reservoirs were low, because operators held water back. In
scenarios for 2030–2050, hydropower removes most of the seasonal storage need. In a dispatch model
of 2040, a one-day planning horizon raises unserved energy by 5%–167%. Three days remove most of
this, except in the long cold winter of 1962/63. Water values that ignore the storage level fail
in that winter. Myopic hydrogen storage roughly doubles the effect. Inflow deficits of the
observed size matter less.

**Keywords:** energy drought, Dunkelflaute, resource adequacy, perfect foresight, rolling horizon,
water values, hydropower, hydrogen storage, long-duration storage, Europe

## Context & scale

Europe plans to run its power system mostly on wind and solar power. In winter, both can stay low
for days or weeks while demand for heating is high. In these energy droughts, stored energy keeps
supply going. The largest store Europe already has is the water in the reservoirs of the Alps,
Scandinavia and Iberia. Future systems will add large hydrogen stores.

Studies that check whether supply is secure usually let their models know the weather of the
whole year in advance. Real operators do not have this knowledge. Each day they must decide how
much water to use now and how much to keep for later. We find that this decision matters more than
the amount of water. Hydropower is a strong buffer. In past energy droughts it covered about one
sixth of the extra demand, and in future systems it replaces most of the need for seasonal
storage. But operators who plan only one day ahead use water too early. Shortfalls in later cold
spells then rise sharply. Planning three days ahead avoids most of this, except in a very long
cold winter such as 1962/63. Dry years of the size seen so far add much less.

For policy, three points follow. Adequacy assessments should test how storage is operated, as well
as how much of it exists. Hydrogen storage needs operating rules that look ahead and take its fill
level into account. And the value of stored water must depend on the fill level, because prices
from a normal year can mislead in an extreme one.

## Introduction

Europe's power system is moving to wind and solar power. In winter, their output can stay low for
days or weeks while demand for heating is high. Such periods of high residual load, that is,
demand minus wind and solar generation, are called energy droughts or Dunkelflauten.<sup>1–4</sup>
They decide how much long-duration storage, firm capacity and transmission a secure supply
needs.<sup>5–7</sup>

Whether supply is secure is checked in adequacy assessments. They simulate the system hour by hour
over many weather years. Most of them solve each year at once, so the model knows the coming
weather. The European Resource Adequacy Assessment assumes that hydro storage is allocated
optimally within the year.<sup>6</sup> Research models of storage needs and of system stress make
the same assumption.<sup>5,21</sup> Grochowicz et al. justify it with the argument that long-term
stores can be run almost as with perfect foresight if their water values are known.<sup>21</sup>
This argument has not been tested in extreme winters with unserved energy as the measure. Studies
of shorter planning horizons report the cost of limited foresight, but not its effect on
supply.<sup>11,12</sup> [Gonzato, Bruninx and Delarue on short-term storage operation and adequacy
indicators: to be added after reading the full text.]

The question matters most for the stores that bridge energy droughts. Reservoir and pumped-storage
hydropower is the largest of them. In the TYNDP 2026 scenarios of the European network operators,
it holds 202–204 TWh in 33 countries.<sup>8</sup> Future systems add hydrogen stores of similar
size, for which no operating practice exists yet. Hydropower has a second risk. Its reservoirs are
filled by rain and snowmelt, which vary from year to year. In 2022, European reservoirs held on
average 10 TWh less than normal for the week (this study). Studies of storage needs use fixed
inflows and consider hydrological droughts secondary.<sup>5</sup> Model studies that include
hydrology find that low reservoirs make energy droughts more likely and longer,<sup>4,9</sup> but
do not report unserved energy. Observed evidence at European scale exists only per
year.<sup>10</sup>

We ask three questions. How much does hydropower contribute in energy droughts, and how do
operators use it? How much seasonal storage does it replace? And how much does missing foresight
raise unserved energy, compared with missing water? We answer them with observed data for
2015–2025, a storage-need calculation for 81 weather years and a dispatch model of 2040. We find
that hydropower is a large buffer and that its operation sets its risk. Short planning horizons
raise unserved energy more than dry years of the observed size. Water values that ignore the fill
level fail in long cold winters.

## Results

### Hydropower covers one sixth of the extra load in observed energy droughts

We identified 33 energy droughts in Europe in 2015–2025, with 392 event days (Methods; data from
the ENTSO-E Transparency Platform<sup>13</sup>). An event is a period in which the 7-day mean
residual load exceeds the 90th percentile of its calendar year. All events started between October
and March. On event days, residual load was on average 50 GW higher than on the other
October–March days (316 versus 265 GW).

Reservoir and pumped-storage hydropower supplied 8.1 GW of these 50 GW, or 16% (Figure 1A). Nuclear
power supplied about as much (7.7 GW). Fossil plants supplied most of the rest (29.2 GW).
Run-of-river output hardly changed. Norway alone added 3.4 GW, the Alpine countries 2.4 GW.

This share holds across 18 definitions of an event, with different smoothing windows and
thresholds. It ranged from 15.0% to 18.9% (Table S1). In the rarest events, hydropower contributed
slightly more.

### Operators hold water back when reservoirs are low

The buffer depended on the water in the reservoirs (Figure 1B). Events that began with low storage
got less help from hydropower. Across events, the hydropower share correlated with the storage
anomaly at the start of the event (Spearman ρ = 0.71, n = 32). In the driest third of events,
hydropower covered 12.7% of the residual load; in the wettest third, it covered 15.5%.

The same holds day by day. We compared winter days with the same European residual load. When
storage was below normal for the week, reservoir and pumped-storage output was 4.3 GW lower (90%
interval 1.1–7.2 GW; Figure 1C). This is 11% of mean winter output. The effect appears in each of
the eight countries with large reservoirs, and its 90% interval excludes zero in six of them
(Table S2). Relative to output, it was largest in Iberia (−56%). In absolute terms, it was largest
in the Nordic countries (−1.8 GW).

Norway shows how the buffer reaches other countries. At the same Norwegian residual load, Norwegian
output did not depend on storage. At the same European residual load, it was 0.94 GW lower when
storage was low. Norway kept covering its own load and exported less.

Turbine capacity did not limit output. Outside Norway, reservoir and pumped-storage plants ran at
9%–57% of their capacity on event days (Table S3). Prices point to the reason. When storage was
low, day-ahead prices relative to Germany were higher in seven of eight countries, by 6–26 EUR/MWh.
Lower output at higher prices means that operators held back water because it was worth more. The
buffer thus depends on an operating decision, made without knowing the coming weather. The model
experiments below test how much this decision matters.

### Hydropower removes most of the seasonal storage need

How large is this buffer in a future system? We computed the storage that would bridge all
deficits in residual load for 81 weather years (1945/46–2025/26), in the TYNDP 2026 systems of 2030,
2040 and 2050 (Methods). We used the sequent-peak algorithm,<sup>2</sup> hourly residual load from
ERA5 weather<sup>14</sup> and Europe as one node, a copper plate. Firm capacity, such as nuclear and
other thermal plants, covers load but does not charge storage. Hydropower adds its natural inflow.

Without hydropower, the worst weather year needs 37, 69 and 152 TWh of storage in 2030, 2040 and
2050 (Figure 2A). With hydropower at normal inflow, it needs 5, 14 and 51 TWh. Hydropower thus
covers 33, 55 and 101 TWh of the seasonal need. Replacing it would take 81, 105 and 106 GW of
extra firm capacity. The remaining need is far below the 202–204 TWh that reservoirs and pumped
storage hold.

Hydropower also changes which winter is worst. Without it, the winter 1962/63 sets the maximum in
all three years, with events of 107–145 days. This winter lies outside the 1982–2016 weather years
of earlier work.<sup>5</sup> With hydropower, the worst case in 2030 and 2040 is a cold spell of 5
and 13 days in January 1985. In 2050, it is again 1962/63 (98 days). As a check, we applied the
method to the observed ENTSO-E data. It gives almost the same storage need with the observed
hydropower dispatch as with our model of inflow (Figure S2).

Less inflow erodes only part of this buffer (Figure 2B). Scaling all inflows by 0.9, 0.8 and 0.7
raises the 2050 need smoothly from 51 to 61, 71 and 81 TWh. There is no threshold. For 2030 and
2040, 30% less inflow adds 1.7 and 4 TWh. Even then, hydropower removes 83%, 74% and 47% of the
need without it. Energy droughts fall in winter, when inflows in the Alps and Scandinavia are small
anyway.

This calculation assumes that every store is used exactly when needed. If each country must
balance alone, the summed need is much larger: 128, 185 and 346 TWh with hydropower (Table S4).
And the copper plate counts only energy. In 2050, storage would have to deliver up to 490 GW, while
hydrogen turbines and hydropower together have about 305 GW. Whether the buffer works in practice
therefore depends on grid limits and on operation. We test both in a dispatch model.

### Short planning horizons raise shortfalls

We used a dispatch model of the European power system in 2040 (TYNDP 2026 National Trends+, built
with PyPSA<sup>15,16</sup>; Methods). It has 50 market zones linked by net transfer capacities. We
ran six severe historical winters: 1958/59, 1962/63, 1963/64, 1965/66, 1984/85 and 1996/97, each
with its own inflow from ERA5 runoff.

The benchmark has perfect foresight. The operator knows the weather and inflow of the whole year,
as European adequacy assessments assume.<sup>6</sup> We replaced it by rolling planning horizons.
Each solve plans a window of hours plus some look-ahead hours. It keeps the window and hands its
storage levels to the next solve. Water left at the end of a window is valued at the water value
of a reference run planned with mean inflow (Methods). This is the setting in which, by the
argument above, water values should make up for the missing foresight. In the main runs, only
hydropower is myopic. Hydrogen, battery and thermal stores follow their perfect-foresight path.

With a one-day horizon (24 h kept, 24 h look-ahead), unserved energy rises by 5% to 167% (Table 1;
Figure 3A). The myopic operator uses water too early. It enters December with 17–30 TWh less
water (1965/66: 5 TWh) and spills 15–31 TWh more. Norway and Sweden take the largest single share
of the extra shortfall (36%–70%).

With a three-day horizon (72 + 72 h), most of the effect disappears. In five of six winters,
unserved energy stays within 3.3% of perfect foresight. The exception is 1962/63, the winter with
the longest cold, with +20%. Its reservoirs are about 20 TWh below the perfect-foresight path on 1
December and on 1 February (Figure 3B).

A longer horizon is not always better. A one-week horizon (168 + 168 h) raised unserved energy by
36% in 1962/63 and by 19% in 1965/66. Both are more than with three days. A one-week solve fixes
168 hours at once and values the remaining water only once per week. We tested this horizon only in
these two winters.

Limited foresight also costs money. With a three-day horizon, operating costs rise by 1.6–8.9
billion EUR (about 1%–7%), through spillage and gas. These cost figures are only roughly
comparable, because hydrogen follows its perfect-foresight path in these runs.

### Myopic hydrogen storage doubles the effect

Future systems rely on hydrogen stores as well as on water. With all stores myopic, the one-day
effect is 1.6–2.2 times as large as with hydropower alone in five winters (1965/66: 1.04 times;
Table 1). The deepest shortfall grows too, in 1962/63 from 130 to 203 GW, mainly in Great Britain
and Germany (hydrogen storage levels in Figure 3C). In 1962/63, even a one-week horizon with all stores myopic raises
unserved energy by 135%. Three quarters of this comes from hydrogen.

### Water values that ignore the fill level fail in a long cold winter

Could better water values replace foresight? For 1962/63, we gave the myopic operator the best
prices a single run can offer: the dual values of the perfect-foresight run of the same winter, at
the end of each window. These values are zero for Norwegian reservoirs in June, because the
perfect-foresight run knows that the spring flood will refill them. A myopic operator with these
values emptied the Norwegian reservoirs in June. They fell from 26.6 to 4.5 TWh by 1 July, against
46.7 TWh with perfect foresight. Unserved energy rose to 34 TWh, twelve times the perfect-foresight
value.

The reason is that a price from one run holds only along that run's path. Once the myopic operator
leaves this path, the price no longer fits its storage level. Water values must therefore depend on
the storage level, as in stochastic dynamic programming. Prices taken from a perfect-foresight
run, or from a normal year, do not.

### Dry years of the observed size matter less than operation

How does this compare with missing water? We scaled the mean inflow by 1.0, 0.85 and 0.7, with
perfect foresight. A cut of 15% marks the edge of what has been observed. The driest of 80 years in
our inflow series is 17% below the mean. European hydropower generation in 2022/23 was 11% below
its 2015–2025 mean.

With normal inflow, the six winters have 0.5–3.6 TWh of unserved energy (Table 2). With 15% less
inflow, it rises by at most 10% (Figure 4A). This is less than the effect of a one-day horizon in
five of six winters. On a copper plate, no winter has unserved energy, even with 30% less inflow.
In the zonal grid, all transfer capacities into the shortage zones are full in 83%–97% of shortage
hours in most winters (Table S5). The reservoir rule curves of the TYNDP data do not cause
shortfalls. At 30% less inflow, removing them changes unserved energy by at most 4 GWh.

A threshold appears only beyond the observed range, and only in winters with long or late cold
(Figure 4). Between 15% and 30% less inflow, unserved energy rises steeply in 1962/63, 1965/66 and
1984/85. It ends 65%, 51% and 49% above its level at normal inflow. Most of the extra shortfall
(67%–76%) occurs in Norway, Sweden and Finland, mostly in February. Nordic reservoirs run low
locally, and the Nordic zones cannot import enough. The timing of inflow matters more than its
annual sum. With each winter's own inflow, unserved energy stays close to the result at normal
inflow (−0.4% to +13%).

## Discussion

Hydropower is a large buffer in European energy droughts. In observed events, it covered as much
of the extra load as nuclear power. In future systems, it covers 33–101 TWh of the seasonal storage
need. Its risk lies mainly in how it is operated. Within the droughts observed so far, the amount
of water limits it less than the planning horizon of its operators.

For adequacy assessments, this makes perfect foresight a blind spot.<sup>6,21</sup> Our results
qualify the argument that water values make perfect foresight a fair approximation. With three
days of foresight and water values from a reference run, the hidden risk is small in most winters.
It is large with one day of foresight, in a winter like 1962/63, and when the water values do not
depend on the storage level. A week is not automatically better than three days. Assessments
should therefore report how sensitive unserved energy is to the operating rule, in the same way as
they report sensitivity to weather. Level-dependent water values, as in the stochastic dynamic
programming that ENTSO-E uses for the Nordic flow-based domains,<sup>6</sup> are the obvious
remedy for hydropower. Like earlier studies of costs,<sup>11,12</sup> we find that longer horizons
remove most of the supply effect, though not all of the cost.

Hydrogen raises the stakes. Future systems add large hydrogen stores, and myopic hydrogen operation
roughly doubles the effect. Hydropower operators have decades of practice with water values.
Hydrogen stores have none. Assessments that assume perfect foresight for hydrogen may therefore
understate risk even more than for hydropower.

The observed data support this view of operation. They show dispatch, which mixes physical limits
with operating choices. ENTSO-E data cannot separate water that was missing from water that
operators held back. Two findings point to holding back. Turbines ran far below capacity outside
Norway and, in part, Sweden. And relative prices rose when storage was low. This fits the view that
past dispatch understates how much hydropower can deliver, because sustained high output was
rarely needed.<sup>9</sup> Eleven years and 33 events are a short record. Great Britain is missing
because its data are incomplete. Norway is the largest single contributor, and its buffer reaches
the rest of Europe through exports.

For storage studies, our results support the assumption that hydrological droughts are
secondary,<sup>5</sup> with two qualifications. First, hydropower itself is a large part of the
seasonal buffer. It is comparable to the total storage needs reported for fully renewable
systems.<sup>5</sup> How inflows, reservoirs and turbines are modeled therefore shapes such
results. Second, in a real grid, water can run short behind transfer limits in long cold winters,
if inflow falls well below the observed range. Transmission toward the Nordic and Alpine reservoirs
protects against both wind lulls and dry years.

Our model results have limits. They cover one system (2040), six winters and a zonal grid with net
transfer capacities. A flow-based or nodal grid could shift where shortfalls occur. The rolling
horizon is a simple operator. Real operators update forecasts and water values during the winter.
Our one-day horizon is therefore a lower bound on foresight, and the three-day horizon with water
values is closer to practice. The water values come from a reference run that knows wind, solar and
load. The ERA5 inflows are compressed to the year-to-year variability of the TYNDP 2024 inflows.
This weakens single extremes: the Alpine drought of 2022 appears as −10% instead of the observed
−18.5%. The stress test cuts all inflows evenly, whereas real droughts are regional. Reservoir rule
curves are soft limits with a penalty of 5,000 EUR/MWh. The storage-need calculation has no power
or grid limits and assumes full reservoirs at the start of each event.

Three extensions follow. A dispatch over all 81 weather years would show how often operation
matters. Water-value curves that depend on the storage level, for hydropower and for hydrogen,
would show how much of the operating risk good rules can remove. And regional drought scenarios,
such as a dry Alpine and Iberian year with a wet Scandinavia, would test the role of location.

## Methods

### Observed data and event definition

We used three data sets of the ENTSO-E Transparency Platform,<sup>13</sup> downloaded as monthly files
from its File Library on 4 June 2026: actual generation per production type (article 16.1.B&C),
actual total load (6.1.A) and the filling of water reservoirs and hydro storage plants (16.1.D).
For the availability check, we added installed capacity per production type (14.1.A) and day-ahead
prices (12.1.D). We used only country-level areas. The panel has 26 countries: the EU-27 without
Cyprus and Malta (no or incomplete data) and Croatia (no country-level data before 2019), plus
Switzerland and Norway. Great Britain is left out because its data are incomplete from 2021 on. We
interpolated gaps of up to 6 h. An hour was used only if all 26 countries reported load and
generation, which held on 3,917 of 4,013 days. Residual load is load minus onshore wind, offshore
wind and solar generation. Dispatchable hydropower is reservoir generation plus gross
pumped-storage generation. Reservoir storage is the weekly sum over the 16 countries with a
complete series (AT, BG, CH, ES, FI, FR, HR, IT, LT, LV, ME, NO, PT, RO, SE, SI). Its anomaly is the
difference to the 2015–2025 mean of the same ISO week.

Events follow run theory. We smoothed daily residual load with a centered 7-day mean. The threshold
is the 90th percentile of the smoothed series in each calendar year. We use a yearly threshold
because the build-out of wind and solar lowers residual load over time. A fixed threshold would put
almost all events in the early years. Events are runs of days above the threshold. Runs separated
by at most 2 days are merged, and events shorter than 3 days are dropped. Event days are compared
with the other October–March days.

Kittel and Schill advise against fixed averaging windows and percentile thresholds for residual
load and recommend zero as threshold.<sup>2</sup> European residual load stays far above zero in
today's system (on average 265 GW on non-event and 316 GW on event winter days). Our events
therefore mark times of relative tightness. For this reason, we report results for 18 variants of
the definition: windows of 1, 3 and 7 days; the 80th, 90th and 95th percentile; and a yearly
threshold or a fixed percentile of linearly detrended residual load (Table S1). This also follows
their point that single-threshold analyses are incomplete.<sup>3</sup>

For the comparison at the same residual load, we sorted October–March days into 20 GW classes of
European residual load. Within each class, we compared mean hydropower output on days with storage
below and above normal, using classes with at least 15 days per group. We weighted the differences
by the number of days. Intervals come from a bootstrap over whole winters (1,000 draws, seed 1),
because days within a winter are not independent. Countries and regions use their own storage
anomaly and the European events. The regions are Nordic (NO and SE; storage of NO, SE and FI),
Alpine (AT, CH, FR, IT and SI) and Iberia (ES and PT). Spearman p values use the Fisher z
approximation and assume independent events, so they are indicative only. Price spreads are
day-ahead prices minus the German price (DE-AT-LU, later DE-LU). This removes the common level of
fuel and carbon prices, including the gas crisis of 2022.

### Seasonal storage need

For every hour *t*, with power in MW and the storage need *K* in MWh, we compute the net load after
run-of-river *n*(*t*) = RL(*t*) − ROR(*t*), the deficit that storage must cover *D*(*t*) = max(0,
*n*(*t*) − *F*), the charging *C*(*t*) = *I*(*t*) + *η* · max(0, −*n*(*t*)), and the sequent-peak
series *K*(*t*) = max(0, *K*(*t* − 1) + *D*(*t*) − *C*(*t*)) (Equation 1). RL is residual load,
ROR the run-of-river and pondage inflow limited to turbine capacity, *I* the natural inflow into
reservoirs and open-loop pumped storage, *F* the firm capacity, and *η* the efficiency of charging
from wind and solar surplus. With *F* = 0, *I* = 0 and *η* = 1, Equation 1 is the sequent-peak
algorithm of Kittel and Schill.<sup>2</sup> Reservoir inflow enters storage without loss, because
water in its own reservoir loses nothing. Firm capacity covers load but does not charge storage;
otherwise, thermal plants could fill the store over months. *K* starts at zero on 1 June of each
hydrological year, that is, with full storage. The storage need is the maximum of *K* within the
year. A second run carries *K* across years to check that the annual balance closes. We use *η* = 1
in the main results and *η* = 0.4 as a sensitivity for reconversion through hydrogen.

Hourly residual load for 33 countries and the weather years 1945–2026 comes from a data set that
combines ERA5 weather<sup>14</sup> with the wind and solar capacities and demand of TYNDP 2026
National Trends+ for 2030, 2040 and 2050<sup>8</sup> (unpublished data). Firm capacity is 0.9 times
thermal plus 0.8 times biomass capacity, which gives 385, 352 and 265 GW. Hydrogen turbines,
batteries, closed-loop pumped storage and demand response do not count as firm, because they only
shift energy in time. Normal inflow is the mean of the 30 TYNDP 2026 inflow samples of each system
year (556, 571 and 568 TWh per year after spillage). The stress test multiplies all natural
inflows by 0.9, 0.8 and 0.7 before the run-of-river limit. The copper plate sums all quantities over
the 33 countries before applying Equation 1. The island case applies it per country and sums the
national maxima.

### Dispatch model

The dispatch model is a research version of Open-TYNDP,<sup>16</sup> built on PyPSA<sup>15</sup>
and solved with MOSEK.<sup>17</sup> It models the TYNDP 2026 National Trends+ system of 2040 with
fixed capacities and no investment, hourly over a hydrological year from June to May. In the main
grid case, the alternating-current buses of each of 50 market zones are merged, and the zones are
linked by their TYNDP net transfer capacities. The copper-plate case merges all zones. Load
shedding costs 10,000 EUR/MWh. Each hydropower plant has a water bus with natural inflow, spillage,
turbine, pump where present, and storage. Weekly minimum and maximum reservoir levels and the
period energy budgets for Norway, Sweden and Greece come from the TYNDP data. Following
ERAA,<sup>6</sup> these bounds are soft, with a penalty of 5,000 EUR/MWh, below the cost of load
shedding. Without this, dry runs are infeasible. Wind, solar and load for each weather year come
from the same data set as the residual load above.

The six winters are those that rank most often among the ten most severe events in the 2040
residual-load catalog, across durations from 24 h to 1,176 h. Natural inflows were derived from
ERA5 runoff.<sup>14</sup> Runoff was summed over the HydroBASINS level-8 catchments<sup>18</sup>
upstream of each plant, shifted by travel time with atlite,<sup>19</sup> and aggregated per TYNDP node
and plant type. The series were detrended, calibrated in lag and seasonal cycle against the TYNDP
2024 inflows of 1982–2007,<sup>20</sup> and scaled to the mean of the TYNDP 2026 samples for 2040.
ERA5 inflows varied 1.45 times as much from year to year as inflows derived from observed
generation, pumping and storage change. We therefore multiplied each series' annual anomaly by
min(1, CV<sub>TYNDP 2024</sub>/CV<sub>ERA5</sub>), where CV is the coefficient of variation of
annual sums (median factor 0.63). After this, the ratio to ENTSO-E 2015–2024 is 1.11. Weekly
correlations with observed inflow are 0.50 for reservoirs and 0.70 for run-of-river (median over
zones with at least 3 TWh per year). The climatological inflow gives every year the mean
hydrological year.

Reservoirs, pondage and open-loop pumped storage start on 1 June at each country's median observed
filling for that week. This is ENTSO-E 2015–2024 data, taken as a share of the country's highest
weekly filling and applied to the TYNDP storage capacity. They must end the year at least as full,
up to the lowest maximum level of the last week; any shortfall costs 20,000 EUR/MWh. Closed-loop
pumped storage, hydrogen stores and batteries are cyclic. Loss-of-load hours count hours with more
than 1 MW of unserved energy anywhere in the system. This threshold removes numerical noise of the
interior-point solutions.

### Rolling-horizon operation

In the myopic runs, each solve covers *W* + *L* hours (whole days). The first *W* hours are kept,
and their final storage levels start the next solve. No store sees beyond its solve. Energy left in
a store at the end of a solve is credited at the price of that store's bus in a reference run at
the same hour. In a linear dispatch, this price is the dual of the storage balance, that is, the
water value. The reference run has perfect foresight, is cyclic, and uses the same weather year
with the climatological inflow. The operator thus plans with mean inflow and then meets the actual
one. All stores start at the reference run's final level. The benchmark is a single solve over the
whole year (*W* = 8,760 h, *L* = 0) with the same start and end credit. The comparison therefore
measures only the missing foresight. To isolate hydropower, all other stores (hydrogen, batteries,
thermal storage of concentrated solar power) must end each solve at least at their level in the
benchmark run. Ramp limits act only within a solve, so hydrogen supply can change at window
boundaries; this does not affect hydropower. We ran *W* + *L* = 24 + 24, 72 + 72 and 168 + 168 h
with each winter's own inflow. In a pilot for 1996/97 with all stores myopic, we also tried a rule
curve from the ENTSO-E weekly median in place of water values. It performed worse (one-day horizon:
unserved energy ×4.6 against ×2.1 with water values), so we did not use it further.

Further details on the methods are in the supplemental information.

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

**Figure 3. Myopic reservoir operation raises unserved energy, most of all with a one-day
horizon.** (A) Change in unserved energy against perfect foresight per winter, for rolling
horizons with only hydropower myopic (blue) and with all stores myopic (orange); darker colors
mark shorter horizons. The 168 + 168 h horizon with only hydropower myopic was run for 1962/63
and 1965/66 only; bars near zero are within 3.3%. (B) Hydropower reservoir and (C) hydrogen
storage in 1962/63 with perfect foresight (black) and rolling horizons (colors as in A); the
24 + 24 h runs with only hydropower and with all stores myopic nearly coincide in (B). Vertical
lines: 1 December and 1 February.

**Figure 4. Within the observed range of droughts, unserved energy hardly responds to inflow.**
(A) Change in unserved energy against normal inflow and (B) loss-of-load hours in the zonal 2040
system against the inflow factor on the climatological mean, for six winters. Black: winters with
long or late cold. Grey area: observed range of inflow deficits. Runs without reservoir rule
curves differ by at most 4 GWh and are not shown. On a copper plate, no winter has unserved
energy at any inflow factor.

## Tables

**Table 1. Additional unserved energy with rolling-horizon reservoir operation.** Unserved energy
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

**Table 2. Unserved energy in the zonal 2040 system under reduced inflow.** Unserved energy in GWh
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
21. Grochowicz, A., Bloomfield, H.C., and Victoria, M. (2026). Resilience metrics to guide back-up
    investments in the power system during extreme weather. Nat. Sustain. 9, 1534–1545.
    10.1038/s41893-026-01897-6.

## Notes for the co-authors (remove before submission)

- **Storyline (third draft):** the paper now tests the perfect-foresight assumption of adequacy
  studies, with hydropower as the case and hydrogen as the outlook. Observed data and the storage
  need show why the operation of hydropower matters; the dispatch results show how much. The
  inflow stress test (F1) is now the comparison case at the end of the results.
- **Dispatch numbers are preliminary.** Tables 1 and 2 and Figures 3 and 4 come from the runs of
  23 November 2026 on the model state before the dispatch audit fixes. On the current model
  (Open-TYNDP research branch `research/tyndp-20261111-hydro`, TYNDP 2026-11-11 data package),
  unserved energy in 2040 T10 1962/63 with perfect foresight is 1,155 GWh, and almost none of it
  is in Great Britain any more. The grid explanation in the F1 section may change. A campaign of
  12 winters, 2040 and 2050, perfect foresight, 24/72/168 h horizons and inflow factors is being
  set up; a second round with all 81 winters follows once the plant availability (Teil A) is fixed.
- **Novelty check (14 December 2026):** Grochowicz et al. 2026 (ref. 21) assume perfect foresight
  and justify it with water values (they cite Brown, Neumann and Riepin 2025, Energy Econ. 147,
  108483). Gonzato, Bruninx and Delarue 2023 (Sustain. Energy Grids Netw. 34, 101005) show that the
  operation of short-term storage changes adequacy indicators. Both Elsevier papers still have to
  be read in full and added to Zotero (ScienceDirect captcha); the introduction has a placeholder
  for Gonzato. Schmidt, Roth and Schill and Schmidt's paper on limited foresight exist only as
  preprints and are not cited. No published study found so far quantifies unserved energy under
  limited foresight for seasonal hydro and hydrogen storage in Europe.
- **Title:** alternatives are "Water values from a normal year fail in Europe's worst energy
  droughts" (if the dual-value result holds on the new model) or the earlier "Reservoir operation
  sets the risk of hydropower in European energy droughts".
- **Length and style:** Joule's typical research article has about 4,000 words of text, 3–5
  figures and 30 references; summary at most 150 words, context & scale at most 300 words, US
  spelling, numbered references, methods after the discussion (article-type page checked 14
  December 2026; it does not say whether methods count). Short sentences, details in tables and
  the supplement.
- **Figures:** drawn by `figures_paper.py` into `figures/paper/` (Cell format, 17.4 cm wide,
  Arial). Figure 3 is now the rolling-horizon figure and Figure 4 the inflow figure. A conceptual
  figure (perfect foresight against a rolling horizon with water values) and the graphical
  abstract are still missing.
- **References 8, 16, 17, 18 and 20** are placeholders: TYNDP 2026 data package (now the
  2026-11-11 package), Open-TYNDP, MOSEK, HydroBASINS and TYNDP 2024 inflows (PECD) still have to
  be added from the original sources (HydroBASINS is not in Zotero).
- **Residual-load data set and the 2040 event catalog** are cited as unpublished data; decide
  whether to cite a companion paper.
- **Left out on purpose:** the weather-consistent inflows for the storage need (E9 in
  `docs/f2_sequent_peak.md`) were computed before the variability compression and stay out until
  rerun; the 1996/97 split "72% from water values" does not hold for 1962/63 and is dropped.
- **Winter 2025/26** (one long event from 4 January 2026, hydro share 17.0% with it) stays out of
  the main period until the Irish data gap of February 2026 is closed.
