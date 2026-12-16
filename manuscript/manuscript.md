# Perfect foresight hides the supply risk of seasonal storage in European energy droughts

*Fourth draft, 16 December 2026. Target: Joule, research article. The dispatch results (Tables 1
and 2, Figures 3 and 4) now come from the current model (TYNDP 2026 data package of 11 November
2026) and twelve weather years. The plant availability of the companion study is not yet included,
so the dispatch numbers may still shift. Open points for the co-authors are at the end.*

**Authors:** [author list, affiliations and lead contact to be completed]

## Summary

Adequacy studies of Europe's future power system let storage operators know the weather of the
whole year in advance. The usual argument is that good water values make real operation almost as
good. We test this for reservoir hydropower, Europe's largest seasonal store. In
observed data for 26 countries (2015–2025), hydropower covered 16% of the extra residual load in
energy droughts. It covered less when reservoirs were low, because operators held water back. In
scenarios for 2030–2050, hydropower removes most of the seasonal storage need. In a dispatch model
of 2040 with twelve severe weather years, a one-day planning horizon more than doubles unserved
energy. Three days or a week add 12%–16%, but single winters reach twelve times the
perfect-foresight value. Water values from a normal year let reservoirs run low before late cold. Myopic hydrogen
storage deepens the longest cold winter. Inflow deficits of the observed size matter less.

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
spells then more than double. Planning three days or a week ahead avoids most of this in most
winters. In single winters with late cold, shortfalls still rise several times. Dry years of the
size seen so far add much less.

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
2015–2025, a storage-need calculation for 81 weather years and a dispatch model of 2040 with twelve
severe weather years. We find that hydropower is a large buffer and that its operation sets its
risk. Short planning horizons raise unserved energy more than dry years of the observed size.
Water values from a normal year let reservoirs run low, which matters in winters with late cold.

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
ran twelve historical weather years, each with its own inflow from ERA5 runoff. Eight of them have
the highest unserved energy in this system over 81 weather years (Methods).

The benchmark has perfect foresight. The operator knows the weather and inflow of the whole year,
as European adequacy assessments assume.<sup>6</sup> We replaced it by rolling planning horizons.
Each solve plans a window of hours plus some look-ahead hours. It keeps the window and hands its
storage levels to the next solve. Water left at the end of a window is valued at the water value
of a reference run planned with mean inflow (Methods). This is the setting in which, by the
argument above, water values should make up for the missing foresight. We first made only
hydropower myopic. Hydrogen, battery and thermal stores then follow their perfect-foresight path.

With perfect foresight, the twelve winters have 9.3 TWh of unserved energy in total (6–1,858 GWh
per winter; Table 1). A one-day horizon (24 h kept, 24 h look-ahead) raises this by 11.3 TWh, or
122% (Figure 3A). Only the mildest winter, 2021/22, is unaffected. A three-day horizon (72 + 72 h)
adds 1.5 TWh (+16%), and a one-week horizon (168 + 168 h) adds 1.2 TWh (+12%).

The extra shortfall with longer horizons sits in a few winters. With three days, eleven winters
change by less than 115 GWh. The exception is 1976/77. There, unserved energy rises from 105 to
1,311 GWh, twelve times the perfect-foresight value. With one week, 1955/56 adds 689 GWh (+50%) and
1976/77 adds 368 GWh. A longer horizon is therefore not always better. In 1955/56 and 1962/63, one
week does worse than three days. The one-week runs hold more water than the three-day runs, so
the fill level does not explain this.

### Water values from a normal year let reservoirs run low

The myopic operator uses water too early (Figure 3B). With a three-day horizon, it enters December
with 10–32 TWh less water than with perfect foresight. It also spills 4–31 TWh more. The Nordic
reservoirs reach their lowest level at 8–23 TWh, against 20–26 TWh with perfect foresight.

The water values explain this. They come from a reference run with mean inflow and hold along its
storage path. On 1 February, that path has 55–69 TWh in the Nordic reservoirs. The myopic operator
is 4–25 TWh below the perfect-foresight path at that date. It still values water at the prices of
the fuller reference path, so it does not save enough.

Whether this causes shortfalls depends on when the cold comes. In 1976/77, the Nordic reservoirs
held 35 TWh on 1 February, against 59 TWh with perfect foresight (Figure 3B). The extra shortfall
came in January and February 1977, and 75% of it occurred in Norway, Sweden and Finland. This
winter was not dry. Its Nordic inflow was 5% above the mean of our series. In 1996/97, the driest
Nordic year of the twelve (−23%), a three-day horizon added only 3%.

### Myopic hydrogen storage deepens the longest cold winter

Future systems rely on hydrogen stores as well as on water. With all stores myopic, a three-day
horizon raises unserved energy by 2.5 TWh (+27%), and a one-day horizon by 15.3 TWh (+164%; Table 1).
The other stores, mainly hydrogen, thus add 72% and 35% to the effect of myopic hydropower. With
one week, they add nothing.

Most of the hydrogen effect falls in the long cold winter of 1962/63. With three days, unserved
energy rises by 72%, against 2% when only hydropower is myopic. The myopic hydrogen stores fall to
about 2 TWh by mid-February, two weeks before the perfect-foresight path (Figure 3C). The deepest shortfall grows from 33 to 57 GW,
and with a one-day horizon to 153 GW. The Netherlands, Belgium and Germany take the largest shares
of the extra shortfall.

### Dry years of the observed size matter less than operation

How does this compare with missing water? We scaled the mean inflow by 1.0, 0.85 and 0.7, with
perfect foresight. A cut of 15% lies near the edge of what has been observed. The driest of 80 years in
our inflow series is 17% below the mean. European hydropower generation in 2022/23 was 11% below
its 2015–2025 mean.

With 15% less inflow, unserved energy rises by 5% in total, and by at most 9% in any winter (Table 2;
Figure 4). That is 0.5 TWh over all winters, against 1.5 TWh for a three-day and 11.3 TWh for a
one-day horizon. On a copper plate, no winter has unserved energy, even with 30% less inflow. In
the zonal grid with 30% less inflow, all transfer capacities into the shortage zones are full in
84%–100% of shortage hours (median 95%).

A threshold appears only beyond the observed range, and only in winters with long or late cold
(Figure 4). With 30% less inflow, unserved energy rises by 1,287 GWh in 1965/66 (+74%), 847 GWh in
1962/63 (+63%) and 631 GWh in 1984/85 (+35%). Most of this extra shortfall (71%–77%) occurs in
Norway, Sweden and Finland. Nordic reservoirs run low locally, and the Nordic zones cannot import
enough. The timing of inflow matters more than its annual sum. With each winter's own inflow,
unserved energy stays close to the result at normal inflow (−16% to +16%). In 1965/66, inflow was
26% above the mean, yet unserved energy fell by only 4%.

## Discussion

Hydropower is a large buffer in European energy droughts. In observed events, it covered as much
of the extra load as nuclear power. In future systems, it covers 33–101 TWh of the seasonal storage
need. Its risk lies mainly in how it is operated. Within the droughts observed so far, the amount
of water limits it less than the planning horizon of its operators.

For adequacy assessments, this makes perfect foresight a blind spot.<sup>6,21</sup> Our results
qualify the argument that water values make perfect foresight a fair approximation. With three
days or a week of foresight and water values from a reference run, the hidden risk is small in
most winters. It is large with one day of foresight. And it is large in single winters with late
cold, such as 1976/77, because water values from a normal year do not respond to the low fill
level. A week is not automatically better than three days. Assessments
should therefore report how sensitive unserved energy is to the operating rule, in the same way as
they report sensitivity to weather. Level-dependent water values, as in the stochastic dynamic
programming that ENTSO-E uses for the Nordic flow-based domains,<sup>6</sup> are the obvious
remedy for hydropower.

Hydrogen raises the stakes. Future systems add large hydrogen stores, and myopic hydrogen operation
adds a third to almost three quarters to the effect of one- and three-day horizons, most of it in
the longest cold winter. Hydropower
operators have decades of practice with water values.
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

Our model results have limits. They cover one system (2040), twelve weather years and a zonal grid
with net transfer capacities. A flow-based or nodal grid could shift where shortfalls occur. The rolling
horizon is a simple operator. Real operators update forecasts and water values during the winter.
Our one-day horizon is therefore a lower bound on foresight, and the three-day horizon with water
values is closer to practice. The water values come from a reference run that knows wind, solar and
load. The ERA5 inflows are compressed to the year-to-year variability of the TYNDP 2024 inflows.
This weakens single extremes: the Alpine drought of 2022 appears as −10% instead of the observed
−18.5%. The stress test cuts all inflows evenly, whereas real droughts are regional. Reservoir rule
curves are soft limits with a penalty of 5,000 EUR/MWh. The storage-need calculation has no power
or grid limits and assumes full reservoirs at the start of each event.

Three extensions follow. A dispatch over all 81 weather years would show how often operation
matters, since the effect concentrates in single winters. Water-value curves that depend on the storage level, for hydropower and for hydrogen,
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
and solved with MOSEK.<sup>17</sup> It models the TYNDP 2026 National Trends+ system of 2040
(data package of 11 November 2026<sup>8</sup>) with fixed capacities and no investment, hourly over
a hydrological year from June to May. In the main grid case, the alternating-current buses of each
of 50 market zones are merged, and the zones are linked by their TYNDP net transfer capacities. The copper-plate case merges all zones. Load
shedding costs 10,000 EUR/MWh. Each hydropower plant has a water bus with natural inflow, spillage,
turbine, pump where present, and storage. Weekly minimum and maximum reservoir levels and the
period energy budgets for Norway, Sweden and Greece come from the TYNDP data. Following
ERAA,<sup>6</sup> these bounds are soft, with a penalty of 5,000 EUR/MWh, below the cost of load
shedding. Without this, dry runs are infeasible. Wind, solar and load for each weather year come
from the same data set as the residual load above.

The twelve weather years are the test set of a companion adequacy study with the same model
(unpublished data). Eight of them have the highest unserved energy in the zonal 2040 system over
81 weather years (1955/56, 1958/59, 1962/63, 1965/66, 1984/85, 1986/87, 1996/97 and 2005/06).
Three contain summer heat waves (1976/77, 1983/84 and 2021/22), and 1963/64 is a cold winter of
our earlier selection. Natural inflows were derived from
ERA5 runoff.<sup>14</sup> Runoff was summed over the HydroBASINS level-8 catchments<sup>18</sup>
upstream of each plant, shifted by travel time with atlite,<sup>19</sup> and aggregated per TYNDP node
and plant type. The series were detrended, calibrated in lag and seasonal cycle against the TYNDP
2024 inflows of 1982–2007,<sup>20</sup> and scaled to the mean of the 30 TYNDP 2026 samples for
2040. The modeled plants receive 598 TWh per year.
ERA5 inflows varied 1.45 times as much from year to year as inflows derived from observed
generation, pumping and storage change. We therefore multiplied each series' annual anomaly by
min(1, CV<sub>TYNDP 2024</sub>/CV<sub>ERA5</sub>), where CV is the coefficient of variation of
annual sums (median factor 0.63). After this, the ratio to ENTSO-E 2015–2024 is 1.11. Weekly
correlations with observed inflow are 0.50 for reservoirs and 0.70 for run-of-river (median over
zones with at least 3 TWh per year). The climatological inflow gives every year the mean
hydrological year.

In the inflow runs, reservoirs, pondage and open-loop pumped storage start on 1 June at each
country's median observed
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
one. All stores start at the reference run's final level and have no end condition besides this
credit. The benchmark is a single solve over the
whole year (*W* = 8,760 h, *L* = 0) with the same start and end credit. The comparison therefore
measures only the missing foresight. We ran *W* + *L* = 24 + 24, 72 + 72 and 168 + 168 h with each
winter's own inflow, once with all stores myopic and once with only hydropower myopic. In the second
case, all other stores (hydrogen, batteries, thermal storage of concentrated solar power) must end
each solve at least at their level in the benchmark run. This bound is soft, with a penalty of
20,000 EUR/MWh. Ramp limits act only within a solve, so hydrogen supply can change at window
boundaries; this does not affect hydropower.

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
- Table S5. Dispatch results per weather year and zone under reduced inflow and with the year's
  own inflow.
- Table S6. Rolling-horizon results per winter: unserved energy, loss-of-load hours, peak
  shortfall, storage levels, spillage and costs.
- Figure S1. Storage need against firm capacity (0–600 GW), with and without hydropower.
- Figure S2. Check of the storage-need method against observed ENTSO-E dispatch 2015–2025.
- Figure S3. Events and yearly thresholds of the observed residual load, 2015–2025.
- Figure S4. Water and hydrogen storage levels in all twelve weather years with perfect foresight
  and rolling horizons.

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

**Figure 3. Myopic operation raises unserved energy, most of all with a one-day horizon and in
single winters with late cold.** (A) Additional unserved energy against perfect foresight per
weather year, zonal 2040 system, for rolling horizons with only hydropower myopic (blue) and with
all stores myopic (orange); darker colors mark shorter horizons. (B) Nordic hydropower reservoirs
(Norway, Sweden, Finland) in 1976/77 with perfect foresight (black) and with only hydropower myopic
(blues as in A). (C) Hydrogen storage in 1962/63 with perfect foresight (black) and all stores
myopic (oranges as in A). Vertical lines: 1 December and 1 February.

**Figure 4. Within the observed range of droughts, unserved energy hardly responds to inflow.**
(A) Additional unserved energy against normal inflow and (B) loss-of-load hours in the zonal 2040
system against the inflow factor on the climatological mean, with perfect foresight, for twelve
weather years. Black: 1962/63, 1965/66 and 1984/85, the winters with the largest increase. Grey
area: observed range of inflow deficits. On a copper plate, no winter has unserved energy, even at
0.7.

## Tables

**Table 1. Additional unserved energy with rolling-horizon operation.** Unserved energy with
perfect foresight (PF) in GWh (loss-of-load hours), and the change against PF in GWh, with the
change in percent or the ratio to PF (×) in brackets, for horizons of kept plus look-ahead hours,
zonal 2040 system. All runs use the year's own inflow; "hydro" means only hydropower is myopic,
"all" means all stores are myopic. The decreases in 1983/84, 1984/85 and 1986/87 come from June
hours with unserved energy (7–35 GWh) that only the PF run has.

| Winter | PF | 168 + 168 h, hydro | 72 + 72 h, hydro | 24 + 24 h, hydro | 168 + 168 h, all | 72 + 72 h, all | 24 + 24 h, all |
|---|---|---|---|---|---|---|---|
| 1955/56 | 1,387 (300) | +689 (+50%) | +112 (+8%) | +2,753 (+198%) | +701 (+51%) | +92 (+7%) | +2,641 (+190%) |
| 1958/59 | 313 (135) | +1 (0%) | +46 (+15%) | +138 (+44%) | +12 (+4%) | +61 (+20%) | +254 (+81%) |
| 1962/63 | 1,543 (348) | +156 (+10%) | +26 (+2%) | +2,296 (+149%) | +143 (+9%) | +1,106 (+72%) | +6,028 (×5) |
| 1963/64 | 70 (89) | 0 (0%) | +1 (+1%) | +82 (+118%) | +1 (+1%) | +1 (+1%) | +87 (+125%) |
| 1965/66 | 1,661 (153) | +2 (0%) | +93 (+6%) | +1,326 (+80%) | +21 (+1%) | +88 (+5%) | +1,323 (+80%) |
| 1976/77 | 105 (97) | +368 (×4) | +1,206 (×12) | +3,293 (×32) | +327 (×4) | +1,199 (×12) | +3,273 (×32) |
| 1983/84 | 44 (162) | −35 (−80%) | −35 (−80%) | +67 (+154%) | −35 (−80%) | −35 (−80%) | +74 (+169%) |
| 1984/85 | 1,858 (317) | −14 (−1%) | +3 (0%) | +507 (+27%) | −14 (−1%) | +4 (0%) | +653 (+35%) |
| 1986/87 | 1,601 (334) | −6 (0%) | −6 (0%) | +111 (+7%) | −6 (0%) | −6 (0%) | +113 (+7%) |
| 1996/97 | 458 (162) | +3 (+1%) | +16 (+3%) | +465 (+102%) | +2 (0%) | +14 (+3%) | +657 (+144%) |
| 2005/06 | 295 (104) | +1 (0%) | +9 (+3%) | +310 (+105%) | +2 (+1%) | +7 (+2%) | +218 (+74%) |
| 2021/22 | 6 (17) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| Sum | 9,339 (2,218) | +1,165 (+12%) | +1,469 (+16%) | +11,348 (+122%) | +1,153 (+12%) | +2,531 (+27%) | +15,320 (+164%) |

**Table 2. Unserved energy in the zonal 2040 system under reduced inflow.** Unserved energy in GWh
(loss-of-load hours), with perfect foresight, starting from the observed median filling. Inflow
factors apply to the climatological mean of 598 TWh per year; "own inflow" is the ERA5 inflow of
the year.

| Winter | ×1.0 | ×0.85 | ×0.7 | Own inflow | Copper plate, ×0.7 |
|---|---|---|---|---|---|
| 1955/56 | 1,214 (290) | 1,292 (291) | 1,581 (513) | 1,390 (300) | 0 (0) |
| 1958/59 | 312 (134) | 317 (134) | 325 (148) | 313 (135) | 0 (0) |
| 1962/63 | 1,350 (331) | 1,422 (338) | 2,197 (858) | 1,543 (348) | 0 (0) |
| 1963/64 | 69 (76) | 70 (76) | 84 (76) | 71 (89) | 0 (0) |
| 1965/66 | 1,729 (146) | 1,841 (306) | 3,015 (726) | 1,661 (153) | 0 (0) |
| 1976/77 | 98 (86) | 100 (97) | 215 (230) | 105 (97) | 0 (0) |
| 1983/84 | 7 (15) | 8 (15) | 9 (15) | 9 (15) | 0 (0) |
| 1984/85 | 1,787 (248) | 1,850 (248) | 2,418 (714) | 1,843 (247) | 0 (0) |
| 1986/87 | 1,549 (291) | 1,623 (298) | 1,837 (564) | 1,594 (299) | 0 (0) |
| 1996/97 | 464 (162) | 505 (162) | 551 (168) | 458 (162) | 0 (0) |
| 2005/06 | 272 (102) | 278 (102) | 284 (103) | 296 (104) | 0 (0) |
| 2021/22 | 7 (17) | 7 (17) | 7 (17) | 6 (17) | 0 (0) |
| Sum | 8,856 (1,898) | 9,313 (2,084) | 12,525 (4,132) | 9,287 (1,966) | 0 (0) |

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
   and KPI dashboard (data packages of 21 August and 11 November 2026). [Full reference and URL to
   be added.]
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

- **Storyline:** the paper tests the perfect-foresight assumption of adequacy studies, with
  hydropower as the case and hydrogen as the outlook. Observed data and the storage need show why
  the operation of hydropower matters; the dispatch results show how much. The inflow stress test
  (F1) is the comparison case at the end of the results.
- **Dispatch numbers (fourth draft):** all dispatch results come from the campaign of 14–16
  December 2026 on the current model (Open-TYNDP research branch `research/tyndp-20261111-hydro`,
  TYNDP data package of 11 November 2026, case with Other Non-RES bands), zonal grid T10, twelve
  weather years. The plant availability of the companion study (measured outages and reserves) is
  not included yet; a second round with all 81 weather years follows once it is fixed. Report:
  `D:/js2644/projekte/dunkelflauten-paper/hydro_neurechnung_2026-12-14/Bericht.md`; every number
  in the text is in `auswertung/kennzahlen_2040.txt` there.
- **2050 is left out.** The same campaign ran for 2050, but unserved energy is very high (32 TWh in
  1962/63 with perfect foresight), and the companion study sees the same and suspects a model
  error. The 2050 runs stay out until that is resolved.
- **Changed with the new numbers:** 1976/77 is now the key winter for hydropower (twelvefold
  unserved energy with a three-day horizon). It is not a dry year in our inflow series; the shortfall
  comes from low Nordic reservoirs before cold in January and February 1977. The hydrogen effect is
  now concentrated in 1962/63 and smaller in total ("adds a third to two thirds", no longer
  "doubles"). The earlier result "water values that ignore the fill level fail" (34 TWh with dual
  values of the perfect-foresight run, 1962/63) came from the old model and was not rerun; it is
  dropped for now. The 1996/97 rule-curve pilot and the runs without rule curves are also dropped.
- **Open questions from the number check (16 December 2026):** (1) Why a one-week horizon does
  worse than three days in 1955/56 and 1962/63, although the one-week runs hold more Nordic water.
  (2) Operating costs are no longer reported: the cost rise of the myopic runs is mostly penalty for
  leaving the soft reservoir limits, not fuel. (3) The model receives 598 of the 612 TWh per year of
  the inflow series; the gap about equals Albania and Bosnia and Herzegovina, which may be missing
  in the model. (4) The figure "Alpine drought of 2022 appears as −10%" (Discussion) comes from the
  earlier inflow check and needs a stated definition.
- **Novelty check (14 December 2026):** Grochowicz et al. 2026 (ref. 21) assume perfect foresight
  and justify it with water values (they cite Brown, Neumann and Riepin 2025, Energy Econ. 147,
  108483). Gonzato, Bruninx and Delarue 2023 (Sustain. Energy Grids Netw. 34, 101005) show that the
  operation of short-term storage changes adequacy indicators. Both Elsevier papers still have to
  be read in full and added to Zotero (ScienceDirect captcha); the introduction has a placeholder
  for Gonzato. Schmidt, Roth and Schill and Schmidt's paper on limited foresight exist only as
  preprints and are not cited. No published study found so far quantifies unserved energy under
  limited foresight for seasonal hydro and hydrogen storage in Europe.
- **Title:** alternatives are "Water values from a normal year let reservoirs run low in
  Europe's energy droughts" or the earlier "Reservoir operation sets the risk of hydropower in
  European energy droughts".
- **Length and style:** Joule's typical research article has about 4,000 words of text, 3–5
  figures and 30 references; summary at most 150 words, context & scale at most 300 words, US
  spelling, numbered references, methods after the discussion (article-type page checked 14
  December 2026; it does not say whether methods count). Short sentences, details in tables and
  the supplement.
- **Figures:** drawn by `figures_paper.py` into `figures/paper/` (Cell format, 17.4 cm wide,
  Arial). Figures 3 and 4 now show additional unserved energy in GWh, because percentages on the
  small base of some winters (1976/77: 105 GWh) are misleading. A conceptual figure (perfect
  foresight against a rolling horizon with water values) and the graphical abstract are still
  missing.
- **References 8, 16, 17, 18 and 20** are placeholders: TYNDP 2026 data package (now the
  2026-11-11 package), Open-TYNDP, MOSEK, HydroBASINS and TYNDP 2024 inflows (PECD) still have to
  be added from the original sources (HydroBASINS is not in Zotero).
- **Residual-load data set and the 2040 event catalog** are cited as unpublished data; decide
  whether to cite a companion paper.
- **Left out on purpose:** the weather-consistent inflows for the storage need (E9 in
  `docs/f2_sequent_peak.md`) were computed before the variability compression and stay out until
  rerun. The storage need (F2) still uses the TYNDP data package of 21 August 2026.
- **Winter 2025/26** (one long event from 4 January 2026, hydro share 17.0% with it) stays out of
  the main period until the Irish data gap of February 2026 is closed.
