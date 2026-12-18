# Graph Report - food-affordability-powerbi  (2026-10-30)

## Corpus Check
- Corpus is ~36,061 words - fits in a single context window. You may not need a graph.

## Summary
- 241 nodes · 346 edges · 18 communities (17 shown, 1 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 38 edges (avg confidence: 0.88)
- Token cost: 847,044 input · 0 output

## Community Hubs (Navigation)
- Inflation & Rice DAX Measures
- Build & Validation Scripts
- Web Dashboard Code
- Hunger, FX & Wage Data
- Power BI Project Builder
- GDP & Price Measures
- Web Page 1 KPIs
- Web Regions Cross-filter
- Rice Policy Shock
- Power BI Page 1 Preview
- Power BI Regions Page
- Web Date Slicer View
- Web Hunger Page
- Power BI Hunger Page
- Brand Logo
- Rice Shock Page Pair
- Bigger Picture Page Pair
- Hunger Page Pair

## God Nodes (most connected - your core abstractions)
1. `Latest Month` - 11 edges
2. `draw()` - 11 edges
3. `Web Dashboard Page 1 - Bigger Picture (screenshot)` - 11 edges
4. `Inflation query` - 9 edges
5. `Four Story Pages (Bigger picture, Rice shock, Hunger, Where it hurts most)` - 7 edges
6. `Selected Region Key` - 7 edges
7. `fnToNumber` - 7 edges
8. `RicePrice query` - 7 edges
9. `Page 4: Where it hurts most` - 7 edges
10. `psa_table()` - 6 edges

## Surprising Connections (you probably didn't know these)
- `RicePrice query` --shares_data_with--> `Sheet psa_rice_prices`  [EXTRACTED]
  power_query.m → graphify-out/converted/ph_food_economy_raw_f20bf734.md
- `Inflation query` --shares_data_with--> `Sheet psa_inflation`  [EXTRACTED]
  power_query.m → graphify-out/converted/ph_food_economy_raw_f20bf734.md
- `GDP query` --shares_data_with--> `Sheet psa_gdp_growth`  [EXTRACTED]
  power_query.m → graphify-out/converted/ph_food_economy_raw_f20bf734.md
- `Region query` --shares_data_with--> `Sheet region_lookup`  [EXTRACTED]
  power_query.m → graphify-out/converted/ph_food_economy_raw_f20bf734.md
- `Expected card values (GDP 2.3%, USD/PHP 62.62, inflation 7.2%, rice ₱50.10, rice infl 20.3%, hunger 22.6%)` --semantically_similar_to--> `kpiFor()`  [INFERRED] [semantically similar]
  preview/report_layout.html → web-dashboard/index.html

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Latest vs Year-Ago Time Intelligence Pattern** — measures_latest_month, measures_year_ago_month, measures_rice_price_change_yoy, measures_peso_weakening_yoy, measures_gdp_slowdown_pts, readme_filter_following_kpis [INFERRED 0.85]
- **Raw Sheet to Clean Table ETL (Power Query reading raw workbook via fnToNumber)** — power_query_rawfile, power_query_fntonumber, power_query_riceprice, power_query_inflation, power_query_pesopower, power_query_gdp, power_query_fx, power_query_hunger, power_query_wage [EXTRACTED 1.00]
- **Regional Rice Pressure Targeting (relief allocation)** — readme_report_question, measures_rice_inflation_vs_national_pts, measures_rice_pressure_flag, measures_rice_pressure_colour, measures_regional_rice_inflation [INFERRED 0.85]
- **Dashboard render flow driven by draw()** — web_dashboard_index_draw, web_dashboard_index_linechart, web_dashboard_index_bars, web_dashboard_index_regionbars, web_dashboard_index_regiontable, web_dashboard_index_crossfiltercards, web_dashboard_index_fill [EXTRACTED 1.00]
- **dash.calc derived datasets mirroring DAX measures** — web_dashboard_index_calc_kpi, web_dashboard_index_calc_fx_forecast, web_dashboard_index_calc_above [INFERRED 0.85]
- **Four story pages mirrored between web dashboard and Power BI report preview** — web_dashboard_index_page_economy, web_dashboard_index_page_rice, web_dashboard_index_page_hunger, web_dashboard_index_page_regions, preview_report_layout_page_bigger_picture, preview_report_layout_page_rice_shock, preview_report_layout_page_hunger, preview_report_layout_page_where_it_hurts [INFERRED 0.85]
- **Macro story: slowing growth, strong dollar, returning inflation** — preview_powerbi_page1_bigger_picture_headline, preview_powerbi_page1_bigger_picture_gdp_growth_chart, preview_powerbi_page1_bigger_picture_usd_php_chart, preview_powerbi_page1_bigger_picture_inflation_chart [INFERRED 0.95]
- **Rice import policy sequence driving the price swing** — preview_powerbi_page2_rice_shock_eo62_tariff_cut, preview_powerbi_page2_rice_shock_rice_import_suspension, preview_powerbi_page2_rice_shock_price_indexed_tariff [EXTRACTED 1.00]
- **Visuals filtered by the date slicer** — preview_web_page1_bigger_picture_date_slicer, preview_web_page1_bigger_picture_gdp_growth_chart, preview_web_page1_bigger_picture_usd_php_chart, preview_web_page1_bigger_picture_inflation_chart [EXTRACTED 1.00]
- **Visuals filtered by date slicer** — preview_web_page1_date_slicer_2026_date_slicer, preview_web_page1_date_slicer_2026_kpi_cards, preview_web_page1_date_slicer_2026_gdp_growth_chart, preview_web_page1_date_slicer_2026_peso_usd_chart, preview_web_page1_date_slicer_2026_inflation_chart [INFERRED 0.85]
- **Cross-filter interaction: slicer, chart, table drive KPI cards** — preview_web_page4_crossfilter_barmm_island_group_slicer, preview_web_page4_crossfilter_barmm_rice_inflation_by_region_chart, preview_web_page4_crossfilter_barmm_regional_detail_table, preview_web_page4_crossfilter_barmm_regional_kpi_cards [EXTRACTED 1.00]

## Communities (18 total, 1 thin omitted)

### Community 0 - "Inflation & Rice DAX Measures"
Cohesion: 0.09
Nodes (39): Sheet bsp_outlook, Sheet region_lookup, Food Inflation, Food Inflation (Latest), Headline (story text), Headline Inflation, Headline Inflation (Latest), Inflation Colour (+31 more)

### Community 1 - "Build & Validation Scripts"
Cohesion: 0.09
Nodes (9): long_monthly(), http(), psa_table(), ph_food_economy_raw.xlsx (raw workbook), index.html (redirect to dashboard.html), RawFile parameter, body(), svg_chart() (+1 more)

### Community 2 - "Web Dashboard Code"
Cohesion: 0.10
Nodes (20): Power BI report layout preview (report_layout.html), Expected card values (GDP 2.3%, USD/PHP 62.62, inflation 7.2%, rice ₱50.10, rice infl 20.3%, hunger 22.6%), Island group slicer (Luzon, Visayas, Mindanao, National), Preview page 4 · Where it hurts most, Web dashboard (index.html), bars(), dash.calc('above') Regions above national rice inflation, dash.calc('fx_forecast') USD/PHP trend projection (+12 more)

### Community 3 - "Hunger, FX & Wage Data"
Cohesion: 0.11
Nodes (17): Sheet ecb_fx (monthly, incl. PROVISIONAL Oct 2026), Sheet ecb_fx_daily, Sheet ncr_min_wage, Sheet sws_hunger, Calendar table (DAX), Hunger Rate, Hunger Rate (Latest), Hunger Rate (Low) (+9 more)

### Community 4 - "Power BI Project Builder"
Cohesion: 0.13
Nodes (11): container(), ref(), textbox(), visual(), Sheet rice_policy_events (EO 62, EO 93, EO 105), Events query, README: Food Affordability PH 2026, Department of Agriculture (+3 more)

### Community 5 - "GDP & Price Measures"
Cohesion: 0.16
Nodes (16): Sheet psa_gdp_growth, Sheet psa_inflation, Sheet psa_peso_power, Sheet psa_rice_prices, Economy Headline, GDP Growth, GDP Growth (Latest), GDP Growth (Year Earlier) (+8 more)

### Community 6 - "Web Page 1 KPIs"
Cohesion: 0.21
Nodes (15): BSP 2-4% inflation target, Date Range Slicer (From/To, quick ranges, Reset filters), ECB reference exchange rates, Chart: GDP growth by quarter (bar, PSA), Chart: Inflation headline vs food (line, PSA, BSP 2-4% band shaded), KPI: GDP growth 2026 Q2 = 2.3% (was 5.4%), KPI: Headline inflation = 7.2% (was 1.7%, target 2-4%), KPI: Peso vs a year ago = 9.3% weaker (ECB reference rates) (+7 more)

### Community 7 - "Web Regions Cross-filter"
Cohesion: 0.24
Nodes (10): Web Page 4 Cross-filter (BARMM) Screenshot, BARMM, Cross-filtering (bar/row click switches KPI cards), Date Range Slicer (From/To, Quick range), Island Group Slicer (Luzon/Visayas/Mindanao), PSA (Philippine Statistics Authority), Regional Detail Table (sortable, row-select), Regional KPI Cards (rice inflation, rice price, headline inflation) (+2 more)

### Community 8 - "Rice Policy Shock"
Cohesion: 0.33
Nodes (9): Rice import tariff cut 35%→15% (EO 62, 2024-07-01), Kg of Rice One NCR Minimum-Wage Day Buys line chart, Rice Shock KPI Cards (Rice ₱50.10/kg, +24.5% YoY, inflation 20.3%, 14.9 kg/wage day, best 17.6 kg), NCR Minimum Wage, Price-indexed rice tariff 15-35%, imports resume (2026-01-01), What Changed: Rice Import Policy table, Regular/well-milled rice import suspension (2025-09-01), Rice Retail Price, Philippines (₱/kg) line chart 2024-01 to 2026-09 (+1 more)

### Community 9 - "Power BI Page 1 Preview"
Cohesion: 0.36
Nodes (8): Power BI Page 1 Preview: Bigger Picture, BSP Inflation Target 2-4%, GDP Growth by Quarter Chart (2023 Q1-2026 Q2, 6.4% down to 2.3%), Headline: Growth is slowing, the dollar is strong, and inflation is back, Inflation: Headline vs Food Chart with BSP 2-4% Target, KPI Card Row (GDP 2.3%, P62.62/USD, peso 9.3% weaker YoY, inflation 7.2%, purchasing power 0.73), Purchasing Power of P1 (2018 = 1), Pesos per US Dollar Monthly Average Chart (2024-01 to 2026-09, rising)

### Community 10 - "Power BI Regions Page"
Cohesion: 0.36
Nodes (8): Power BI Page 4 Regions Screenshot, Above National / At or Below Flag, Island Group Slicer (Luzon/Mindanao/National/Visayas), KPI Cards: National Rice Inflation 20.3%, Headline Inflation 7.2%, Rice Price P50.10/kg, Regional Detail Table (Rice P/kg, Change, Rice/Food/All Inflation, Flag), Regional Rice Inflation (Philippines), Rice Inflation by Region Bar Chart (latest month), Rice Inflation by Region: Where Relief Should Go First

### Community 11 - "Web Date Slicer View"
Cohesion: 0.32
Nodes (8): Bigger Picture Page (Page 1), Data Sources (PSA, ECB, DOLE, DA), Date Slicer (From/To + Quick Range), GDP Growth by Quarter Chart, Inflation: Headline vs Food Chart, KPI Cards Row, Pesos per US Dollar Chart, Web Page 1 Screenshot (Date Slicer, 2026)

### Community 12 - "Web Hunger Page"
Cohesion: 0.32
Nodes (8): Click-a-bar Compare Interaction, Date Range Filter (From/To, Quick range, Reset filters), Page 3 - Hunger (Hunger stays stubbornly high), Families Experiencing Involuntary Hunger Bar Chart, Hunger KPI Cards (22.6% latest, 16.1% lowest), The 2026 Rice Shock in the Philippines Dashboard, Web Dashboard Page 3 Hunger (Bar Click State) Screenshot, SWS Hunger Survey

### Community 13 - "Power BI Hunger Page"
Cohesion: 0.38
Nodes (7): Power BI Page 3 Hunger Screenshot, Hunger Stays Stubbornly High (Section 3), Involuntary Hunger Bar Chart (Mar 2025 to Sep 2026), KPI: Families Going Hungry, Latest SWS (22.6%), KPI: Lowest Since Mar 2025 (16.1%), Social Weather Stations (SWS) Hunger Survey, Where It Hurts Most (Section 4, Rice Inflation by Region)

### Community 14 - "Brand Logo"
Cohesion: 0.67
Nodes (4): Brand Palette (#C2410C orange, #FFF7ED cream), Food Affordability PH Logo, Rice Bowl with Grains Motif, Rising Price Trend Line

### Community 15 - "Rice Shock Page Pair"
Cohesion: 0.67
Nodes (4): Preview page 2 · The rice shock, Kg of rice per NCR minimum-wage day, Page 2 · The rice shock, Rice import policy events (EO 62 tariff cut, EO 93 suspension, EO 105 indexed tariff)

### Community 16 - "Bigger Picture Page Pair"
Cohesion: 0.67
Nodes (3): Preview page 1 · Bigger picture, BSP outlook (policy rate, inflation forecasts, 2–4% target), Page 1 · Bigger picture (economy)

## Knowledge Gaps
- **42 isolated node(s):** `ECB (European Central Bank) exchange rates`, `SWS (Social Weather Stations) hunger survey`, `DOLE Wage Boards (RTWPB-NCR)`, `Department of Agriculture`, `Sheet bsp_outlook` (+37 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 63 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Latest Month` connect `Inflation & Rice DAX Measures` to `Build & Validation Scripts`, `GDP & Price Measures`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **What connects `ECB (European Central Bank) exchange rates`, `SWS (Social Weather Stations) hunger survey`, `DOLE Wage Boards (RTWPB-NCR)` to the rest of the system?**
  _42 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Inflation & Rice DAX Measures` be split into smaller, more focused modules?**
  _Cohesion score 0.08636977058029689 - nodes in this community are weakly interconnected._
- **Why does `fnToNumber` connect `Hunger, FX & Wage Data` to `Inflation & Rice DAX Measures`, `GDP & Price Measures`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Should `Build & Validation Scripts` be split into smaller, more focused modules?**
  _Cohesion score 0.0907563025210084 - nodes in this community are weakly interconnected._
- **Why does `Four Story Pages (Bigger picture, Rice shock, Hunger, Where it hurts most)` connect `Inflation & Rice DAX Measures` to `Build & Validation Scripts`, `Hunger, FX & Wage Data`, `GDP & Price Measures`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Should `Web Dashboard Code` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._