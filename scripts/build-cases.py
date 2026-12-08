#!/usr/bin/env python3
"""Builds the six case-study pages from the data below.

Each page is a normal static HTML file in the repository root, so it can be
edited by hand afterwards; re-running this script overwrites them.
    python3 scripts/build-cases.py
"""
import html, os, json, re

SITE = "https://isurumarasinghe.com/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CASES = [
{
 "slug": "case-meta-leads",
 "stitle": "5,364 property leads from a Meta account",
 "num": "Case 01",
 "kicker": "Meta Ads · UAE real estate",
 "title": "5,364 property leads from one Meta account",
 "tag": "Meta Ads · Lead generation",
 "cover": "assets/img/covers/lead-gen.svg",
 "lede": "Lead-form and website-conversion campaigns for property developers and brokerages in the UAE, scaled from AED 40 to AED 500 a day per ad set while holding the account-wide cost per lead at AED 43.75.",
 "desc": "5,364 property leads from one Meta Ads account in the UAE at USD 11.91 average cost per lead, with the Ads Manager report shown in full.",
 "facts": [("Platform","Meta Ads · lead forms and website conversions"),
           ("Market","United Arab Emirates"),
           ("Structure","CBO and ABO, broad and interest stacks, retargeting sequences"),
           ("Reported in","AED · USD converted at the pegged 3.6725")],
 "stats": [("5,364","Leads","Account total"),
           ("USD 11.91","Average cost per lead","AED 43.75"),
           ("USD 63.9K","Amount spent","AED 234,688.78"),
           ("2.16","Average frequency","4.7M accounts reached")],
 "brief": "Developers and brokerages need a steady flow of enquiries the sales floor can call the same day. The job was volume that did not fall apart as budgets went up, in a market where the same buyers see property ads every day of the week.",
 "did": ["Ran lead-form and website-conversion ad sets side by side, so the cheaper mechanic could be found per audience instead of assumed.",
         "Built prospecting on both broad targeting and interest stacks, with retargeting sequences behind each.",
         "Scaled winners from AED 40 to AED 500 a day, judging each increase on frequency as well as cost per lead.",
         "Rotated creative before frequency passed roughly three, which is where cost per lead started to climb in this account."],
 "shots": [("assets/img/results/meta-leads-realestate.jpg",
            "Meta Ads Manager report for Isuru Marasinghe's UAE real estate account, ad sets sorted by leads",
            "Meta Ads Manager · ad sets sorted by leads",
            "What you are looking at: the ten highest-volume ad sets in the account. The leads column runs from 730 down to 196, and the cost-per-lead column beside it from AED 6.48 to AED 53.71. Daily budgets sit between AED 40 and AED 500. The bold row at the bottom is the account total: 5,364 leads, AED 234,688.78 spent, 4,727,354 accounts reached at a 2.16 frequency.")],
 "table": {"head": ["Ad set","Leads","Cost / lead (AED)","Daily budget","Spent (AED)","Reach","Frequency"],
  "rows": [["Lead form · top performer","730","6.48","50","4,732.58","219,977","3.33"],
           ["Conversion leads","419","13.46","40","5,639.38","78,184","3.00"],
           ["Lead form","377","15.77","80","5,946.07","296,158","1.74"],
           ["Conversion leads","365","9.78","50","3,569.00","120,274","3.10"],
           ["Lead form","316","15.25","500","4,817.95","164,071","1.87"],
           ["Lead form","250","13.69","50","3,421.91","278,556","2.08"],
           ["Lead form","216","29.80","200","6,436.00","137,815","2.02"],
           ["Conversion leads","210","52.75","252","11,077.15","80,905","2.73"],
           ["Lead form","207","53.71","161","11,117.78","141,129","2.25"],
           ["Lead form","196","16.64","70","3,262.32","379,188","1.65"],
           ["<strong>Account total</strong>","<strong>5,364</strong>","<strong>43.75</strong>","—","<strong>234,688.78</strong>","<strong>4,727,354</strong>","<strong>2.16</strong>"]],
  "note": "Top ten ad sets by lead volume; the final row is the whole account across 10,212,676 impressions."},
 "result": "The spread between the best and worst ad set is eight times, which is the whole argument for running mechanics against each other rather than picking one. The cheapest ad set delivered 730 leads at AED 6.48, and the account still closed at AED 43.75 per lead after the expensive tests were paid for. Lifetime real-estate spend in the UAE across this and related accounts is around USD 300K.",
},
{
 "slug": "case-crm-closings",
 "stitle": "AED 134.4 Mn+ attributed property deals",
 "num": "Case 02",
 "kicker": "CRM · UAE real estate",
 "title": "From lead to closing: AED 134.4 Mn+ in attributed deals",
 "tag": "CRM · Closed deals",
 "cover": "assets/img/covers/closings.svg",
 "lede": "The same real-estate pipeline followed past the lead form and into the CRM: 84+ marketing-attributed property deal closures, contributing to AED 134.4 Mn+ in off-plan attributed property transaction value, on roughly AED 440K of media spend.",
 "desc": "The CRM behind Isuru Marasinghe's UAE real estate media buying: 84+ marketing-attributed deal closures worth AED 134.4 Mn+ (about USD 36.6M) on roughly USD 120K of ad spend.",
 "facts": [("Source","CRM closed-deals dashboard, off-plan property"),
           ("Market","UAE real estate"),
           ("Media spend","Roughly AED 440,000, about USD 120K, behind the closed pipeline"),
           ("Context","Around USD 300K of lifetime UAE real-estate ad spend to date")],
 "stats": [("84+","Attributed closures","Marketing-attributed"),
           ("USD 36.6M","Attributed value","AED 134,417,569"),
           ("USD 120K","Media spend","≈ AED 440,000"),
           ("305×","Value per dollar","Sale value ÷ media spend")],
 "brief": "Cost per lead is easy to flatter and easy to argue with. The only number a developer or brokerage actually cares about is how much property the pipeline sold, so the leads from the Meta account were followed through the CRM to the closing stage.",
 "did": ["Matched CRM stages back to the ad sets and lead forms that created each record, so closings could be attributed rather than guessed.",
         "Reported on closed value alongside cost per lead every week, which changed which ad sets got budget.",
         "Fed the closing data back into targeting and creative, favouring the audiences that produced deals rather than the ones that produced cheap forms."],
 "shots": [("assets/img/results/crm-closings.jpg",
            "CRM closed-deals snapshot from Isuru Marasinghe's UAE real estate pipeline showing AED 134,417,569 closed",
            "CRM · closed-deals snapshot",
            "What you are looking at: the value card from the CRM dashboard, the combined sale value of the marketing-attributed closings: AED 134,417,569, about USD 36.6M at the pegged rate. Client and project columns are cropped out because the account is under NDA.")],
 "table": {"head": ["Measure","Value","Notes"],
  "rows": [["Attributed closures","84+","Marketing-attributed property deals"],
           ["Attributed transaction value","AED 134,417,569","About USD 36.6M at 3.6725"],
           ["Average per closure","≈ AED 1.6M","Value ÷ closures, about USD 436K"],
           ["Media spend behind the pipeline","≈ AED 440,000","About USD 120K"],
           ["<strong>Value per dirham spent</strong>","<strong>305×</strong>","Sale value, not commission"]],
  "note": "Closed value is the sale value of the properties as recorded in the CRM, not agency revenue or commission."},
 "result": "Three hundred and five dirhams of property transaction value for every dirham of media, across 84+ marketing-attributed closings at an average of about AED 1.6M each. That multiple is the reason the account kept scaling: the conversation with the client stopped being about cost per lead and became about how much pipeline the next AED 100K could buy.",
},
{
 "slug": "case-meta-ecom",
 "stitle": "Purchase-optimised growth on Meta",
 "num": "Case 03",
 "kicker": "Meta Ads · E-commerce",
 "title": "Purchase-optimised growth on Meta",
 "tag": "Meta Ads · Advantage+",
 "cover": "assets/img/covers/ecom-meta.svg",
 "lede": "Advantage+ shopping mixed with creative-led prospecting and retargeting for UAE e-commerce brands, read on a seven-day click window and judged on purchase ROAS rather than clicks.",
 "desc": "Purchase-optimised Meta Ads for UAE e-commerce: 3.55x top ad-set ROAS, 3.02% CTR and USD 0.35 cost per click, with three account views in full.",
 "facts": [("Platform","Meta Ads · Advantage+ shopping and manual campaigns"),
           ("Objective","Purchases, seven-day click attribution"),
           ("Store","Shopify"),
           ("Reported in","AED · USD converted at the pegged 3.6725")],
 "stats": [("3.55×","Top ad-set ROAS","Seven-day click"),
           ("2.24×","Account average ROAS","Blended across the period"),
           ("3.02%","Click-through rate","All placements"),
           ("USD 0.35","Average cost per click","AED 1.27")],
 "brief": "The store needed profitable scale, not a better click price. That meant reading the account at the purchase end of the funnel and keeping creative supply high enough that Advantage+ had something to choose between.",
 "did": ["Ran Advantage+ shopping against manual prospecting so the algorithm and the structure were competing on the same objective.",
         "Kept a dedicated creative test set live at all times and promoted winners into the scaling campaigns.",
         "Read the account on three views, the funnel, the efficiency and the return, rather than optimising one number in isolation.",
         "Held attribution steady on a seven-day click window so week-on-week comparisons meant something."],
 "shots": [("assets/img/results/meta-ecom-roas-1.jpg",
            "Meta Ads Manager funnel view for an e-commerce account managed by Isuru Marasinghe",
            "Account view one · the funnel",
            "What you are looking at: spend against the steps of the purchase funnel. Reading across, the account spent about USD 14,834 (AED 54,480.11) and produced 2,992 adds to cart worth USD 149,595 (AED 549,387.07), then 1,780 checkouts initiated and 626 payment-info submissions, at an average purchase ROAS of 2.24."),
           ("assets/img/results/meta-ecom-roas-2.jpg",
            "Meta Ads Manager efficiency view showing CTR and cost per click for Isuru Marasinghe's e-commerce account",
            "Account view two · the efficiency",
            "What you are looking at: the delivery columns for the same period. 1,421,498 impressions against 400,652 people, a frequency of 3.55, a 3.02% click-through rate, 28,425 link clicks and a cost per click of AED 1.27, which is USD 0.35."),
           ("assets/img/results/meta-ecom-roas-3.jpg",
            "Meta Ads Manager return view showing purchase ROAS up to 4.31 for Isuru Marasinghe's e-commerce account",
            "Account view three · the return",
            "What you are looking at: the same campaigns sorted by purchase ROAS. The creative test set reached 4.31 and the prospecting and retargeting set 3.55, against the 2.24 account average shown in the first view.")],
 "table": {"head": ["Set","Impressions","Reach","Frequency","CTR","Link clicks","CPC","ROAS"],
  "rows": [["Prospecting and retargeting","1,421,498","400,652","3.55","3.02%","28,425","AED 1.27","3.55"],
           ["Creative test set","1,442,564","462,001","3.12","2.25%","22,609","AED 1.36","4.31"]],
  "note": "Purchase ROAS on a seven-day click window. The creative test set carries a lower click-through rate and a higher return, which is why both are kept live."},
 "result": "The test set beat the scaling set on return while losing on click-through rate. That is the case for keeping a separate creative lane rather than judging every ad on the same top-of-funnel metric.",
},
{
 "slug": "case-google-ads",
 "stitle": "Google Ads at a 15.73x return on spend",
 "num": "Case 04",
 "kicker": "Google Ads · E-commerce",
 "title": "Search and Shopping that paid for itself fifteen times over",
 "tag": "Google Ads",
 "cover": "assets/img/covers/ecom-google.svg",
 "lede": "Search and Performance Max campaigns for an online store, built on a tight keyword architecture and a clean product feed, shown as four monthly snapshots straight from the Google Ads overview.",
 "desc": "Google Ads Search and Performance Max returning 15.73x in the best month, with four monthly account snapshots shown in full.",
 "facts": [("Platform","Google Ads · Search and Performance Max"),
           ("Currency","USD, as reported in the account"),
           ("Best month","September 2024, a 15.73× return"),
           ("Range","7.58× to 15.73× across the four snapshots")],
 "stats": [("15.73×","Peak monthly return","September 2024"),
           ("14.19×","August 2024","On USD 1,220 of cost"),
           ("10.98×","May 2025","First eleven days"),
           ("USD 43.7K","Sales across the four","On USD 3,144 of cost")],
 "brief": "A small budget with no room for waste. Every dirham had to land on a query that already wanted the product, which puts the work in the keyword architecture and the feed rather than in bidding tricks.",
 "did": ["Built the account around tight, intent-matched keyword groups instead of broad catch-alls.",
         "Cleaned the product feed so Shopping and Performance Max had accurate titles, categories and availability to work with.",
         "Let Performance Max carry the long tail while Search held the high-intent head terms.",
         "Read the account monthly on conversion value per cost, which is the column these snapshots are sorted on."],
 "shots": [("assets/img/results/google-sep-2024.jpg","Google Ads overview for September 2024 showing a 15.73 return, from an account managed by Isuru Marasinghe","September 2024 · 15.73× return","What you are looking at: the Google Ads overview row for the month. Cost USD 1,260, 210 purchases, USD 19,800 of sales value, and 15.73 in the conversion-value-per-cost column on the right."),
           ("assets/img/results/google-aug-2024.jpg","Google Ads overview for August 2024 showing a 14.19 return, from an account managed by Isuru Marasinghe","August 2024 · 14.19× return","What you are looking at: the same row a month earlier. Cost USD 1,220, 207.6 purchases, USD 17,300 of sales value, 14.19 conversion value per cost."),
           ("assets/img/results/google-dec-2024.jpg","Google Ads overview for December 2024 showing a 7.58 return, from an account managed by Isuru Marasinghe","December 2024 · 7.58× return","What you are looking at: a deliberately throttled month. Cost USD 198, 60 purchases, USD 1,500 of sales value, 7.58 conversion value per cost."),
           ("assets/img/results/google-may-2025.jpg","Google Ads overview for May 2025 showing a 10.98 return, from an account managed by Isuru Marasinghe","1–11 May 2025 · 10.98× return","What you are looking at: a part-month, eleven days only. Cost USD 466, 43.4 purchases, USD 5,120 of sales value, 10.98 conversion value per cost.")],
 "table": {"head": ["Period","Cost","Purchases","Sales value","Conv. value / cost"],
  "rows": [["1–31 Aug 2024","$1,220","207.6","$17,300","14.19"],
           ["1–30 Sep 2024","$1,260","210.0","$19,800","15.73"],
           ["1–31 Dec 2024","$198","60.0","$1,500","7.58"],
           ["1–11 May 2025","$466","43.4","$5,120","10.98"]],
  "note": "Purchase counts are fractional where Google attributes partial conversions. Sales values appear rounded in the platform overview."},
 "result": "Four snapshots rather than one, because a single good month proves nothing. The account held a double-digit return in three of the four, and the weakest month is the one where spend was pulled back hardest.",
},
{
 "slug": "case-tiktok-leads",
 "stitle": "857 property leads from TikTok Ads",
 "num": "Case 06",
 "kicker": "TikTok Ads · UAE real estate",
 "title": "857 property leads from TikTok at USD 39 each",
 "tag": "TikTok Ads · Lead generation",
 "cover": "assets/img/covers/tiktok-leads.svg",
 "lede": "Eighteen months of always-on TikTok buying for a Dubai brokerage: 35 campaigns across the UAE, Canada, the UK, Pakistan and the wider Arabic-speaking market, at a USD 3.47 CPM.",
 "desc": "TikTok Ads case study: 35 campaigns, 9.67M impressions and 857 property leads at USD 39.14 each for a Dubai real estate brokerage.",
 "facts": [("Platform","TikTok Ads Manager"),
           ("Period","23 October 2024 to 21 April 2026"),
           ("Scope","35 campaigns, Smart+ and manual, CBO and daily-budget"),
           ("Markets","UAE, Canada, UK, Pakistan, multi-region Arabic"),
           ("Reported in","AED · USD converted at the pegged 3.6725")],
 "stats": [("USD 33.5K","Media spend","AED 123,179.61"),
           ("857","Leads","Across 35 campaigns"),
           ("USD 39.14","Cost per lead","AED 143.73"),
           ("USD 3.47","CPM","AED 12.74")],
 "brief": "Property advertising on TikTok is mostly reach with nothing behind it. The brief was to treat it as a lead channel: cheap impressions are only worth buying if the form on the other end fills in, so every campaign was judged on cost per lead rather than views.",
 "did": ["Ran developer launches, Arabic-language lead generation and expat targeting as separate campaigns rather than one audience blob.",
         "Tested the same creative across the UAE, Canada, the UK and Pakistan, because the same video can be eighty times cheaper per lead in one market than another.",
         "Used Smart+ where volume justified it and manual CBO where the audience was narrow enough to control by hand.",
         "Kept cheap tests running at AED 20 a day alongside the large launches, which is where the best cost per lead came from."],
 "shots": [("assets/img/results/tiktok-account.jpg",
            "TikTok Ads Manager campaign report for the UAE real estate account managed by Isuru Marasinghe",
            "TikTok Ads Manager · 35 campaigns",
            "What you are looking at: the TikTok Ads Manager campaign table, cropped to the metric columns, with the account totals on the bold row at the bottom. Reading that row: AED 123,179.61 of cost, AED 4.04 cost per click, a AED 12.74 CPM, 9,665,499 impressions, 30,457 destination clicks at a 0.32% click-through rate, and 857 conversions at AED 143.73 each. The conversions column counts property enquiry forms, which is why this case calls them leads. Campaign names and the account name are cropped out because the account is under NDA.")],
 "table": {"head": ["Campaign","Cost","Impressions","Clicks","CTR","Leads","Cost / lead"],
  "rows": [["Tower launch · UAE","AED 49,998.69","4,738,265","13,198","0.28%","307","AED 162.86"],
           ["Community launch · Smart+ · UAE","AED 20,813.45","1,022,629","2,912","0.28%","143","AED 145.55"],
           ["Creative split test · Pakistan","AED 290.40","609,776","3,322","0.54%","83","AED 3.50"],
           ["Recruitment · Smart+","AED 79.71","16,312","140","0.86%","63","AED 1.27"],
           ["Developer launch · Canada · CBO","AED 12,945.69","516,074","2,436","0.47%","44","AED 294.22"],
           ["Arabic-language leads · multi-region","AED 2,484.41","467,246","2,204","0.47%","39","AED 63.70"],
           ["Luxury yachting · UK","AED 6,031.91","124,940","462","0.37%","38","AED 158.73"],
           ["<strong>Account total · 35 campaigns</strong>","<strong>AED 123,179.61</strong>","<strong>9,665,499</strong>","<strong>30,457</strong>","<strong>0.32%</strong>","<strong>857</strong>","<strong>AED 143.73</strong>"]],
  "note": "Seven of the thirty-five campaigns shown, sorted by leads; the final row is the whole account."},
 "result": "An AED 290 split test in Pakistan bought 83 leads at AED 3.50 while a Canadian launch paid AED 294 for each of its 44. Budget followed that spread rather than sitting on an even split, which is how the blended cost per lead landed at AED 143.73 across the account.",
},
{
 "slug": "case-klaviyo",
 "stitle": "Klaviyo email revenue up 55% year on year",
 "num": "Case 05",
 "kicker": "Klaviyo · Lifecycle",
 "title": "Email revenue that grew while the list grew",
 "tag": "Klaviyo · Shopify",
 "cover": "assets/img/covers/email.svg",
 "lede": "Automated flows and a campaign calendar for a Shopify store in Klaviyo. Over twelve months, attributed placed-order value grew 55% and add-to-cart value grew 141% against the year before.",
 "desc": "Klaviyo flows and campaigns for a Shopify store: placed-order value up 55% and add-to-cart value up 141% year on year, both dashboards shown.",
 "facts": [("Platform","Klaviyo on Shopify"),
           ("Period","20 April 2025 to 21 April 2026, against the previous period"),
           ("Split","Flows carried 60% of order value, campaigns 40%"),
           ("Reported in","AED · USD converted at the pegged 3.6725")],
 "stats": [("USD 9.4K","Placed-order value","AED 34,523.69"),
           ("+55%","Year on year","Placed order"),
           ("USD 40.1K","Add-to-cart value","AED 147,288.50"),
           ("+141%","Year on year","Added to cart")],
 "brief": "Paid media had brought the traffic; most of it left without buying. The list was the cheapest place to recover that revenue, so the work was to make the automated flows carry the weight rather than relying on campaign sends.",
 "did": ["Built the core flows first, welcome, browse abandon, cart abandon and post-purchase, before touching the campaign calendar.",
         "Segmented sends by engagement so the list stayed deliverable as it grew past 144,000 recipients.",
         "Tied Klaviyo attribution back to Shopify orders so the numbers in the dashboard matched the store.",
         "Kept campaigns for launches and moments, and let flows do the repeatable revenue."],
 "shots": [("assets/img/results/klaviyo-placed-order.jpg","Klaviyo dashboard showing placed-order value up 55.09% for a store managed by Isuru Marasinghe","Klaviyo · placed order","What you are looking at: attributed placed-order value for the twelve months, AED 34,523.69, with the comparison against the previous period showing +55.09%. The split underneath is campaigns AED 13,829.48 and flows AED 20,694.21."),
           ("assets/img/results/klaviyo-added-to-cart.jpg","Klaviyo dashboard showing add-to-cart value up 141.43% for a store managed by Isuru Marasinghe","Klaviyo · added to cart","What you are looking at: attributed add-to-cart value over the same window, AED 147,288.50, up 141.43% year on year, split campaigns AED 80,743.20 and flows AED 66,545.30.")],
 "table": {"head": ["Conversion metric","Attributed value","Change","Campaigns","Flows"],
  "rows": [["Placed order","AED 34,523.69","+55.09%","AED 13,829.48 (40%)","AED 20,694.21 (60%)"],
           ["Added to cart","AED 147,288.50","+141.43%","AED 80,743.20 (55%)","AED 66,545.30 (45%)"],
           ["Campaign recipients","144,188","&gt;999%","—","—"]],
  "note": "Klaviyo attribution, matched against Shopify orders for the same period."},
 "result": "Flows out-earned campaigns on placed orders while campaigns did the wider reaching. Recipients grew past 144,000 without the revenue per send collapsing, which is the part that usually breaks when a list scales.",
},
{
 "slug": "case-highered-leads",
 "stitle": "902 enrolment enquiries at USD 5.11 each",
 "num": "Case 07",
 "kicker": "Meta Ads \u00b7 UAE higher education",
 "title": "902 enrolment enquiries for a study provider",
 "tag": "Meta Ads \u00b7 Lead generation",
 "cover": "assets/img/covers/lead-gen.svg",
 "lede": "Student-recruitment lead campaigns for an international MBA and professional-qualification provider, run across the UK, the GCC and South Asia. Forty campaigns held a blended cost per lead of USD 5.11. Account and campaign names are blurred for client confidentiality.",
 "desc": "902 enrolment enquiries at USD 5.11 cost per lead across 40 higher-education campaigns on Meta, with the Ads Manager report shown with names blurred.",
 "facts": [("Platform","Meta Ads, lead forms"),
           ("Sector","Higher education, international recruitment"),
           ("Markets","United Kingdom, GCC and South Asia"),
           ("Confidentiality","Account and campaign names blurred")],
 "stats": [("902","Qualified enquiries","Across 40 campaigns"),
           ("USD 5.11","Cost per lead","Blended, all campaigns"),
           ("2.66M","Impressions","995,807 accounts reached"),
           ("12,183","Link clicks","USD 0.38 per click")],
 "brief": "An international study provider needed a steady, affordable flow of prospective-student enquiries across several markets, for programmes ranging from MBAs to teaching diplomas, without the cost per lead drifting as the campaigns scaled.",
 "did": ["Ran a separate lead-form campaign per market and programme, so cost per lead could be read by audience rather than averaged across everything.",
         "Held a blended USD 5.11 cost per lead across forty campaigns over the period.",
         "Matched creative and offers to each region intake calendar, so spend followed the application windows."],
 "shots": [("assets/img/results/highered-leads.jpg",
            "Meta Ads Manager campaigns view for a higher-education account, forty lead campaigns, 902 leads at USD 5.11, account and campaign names blurred",
            "Meta Ads Manager, campaigns sorted by leads",
            "What you are looking at: forty lead-generation campaigns with the account and campaign names blurred for confidentiality. The totals row reads 902 leads at USD 5.11 each, 2,662,641 impressions, 995,807 accounts reached and 12,183 link clicks at USD 0.38.")],
 "result": "Forty campaigns across three regions settling at USD 5.11 a lead is the argument for structuring recruitment by market rather than running one global campaign: each intake could be read, funded and timed on its own numbers instead of an average that hides the expensive markets behind the cheap ones.",
},
{
 "slug": "case-fitout-whatsapp",
 "stitle": "WhatsApp demand for a fit-out studio",
 "num": "Case 08",
 "kicker": "Meta Ads \u00b7 UAE interior design and fit-out",
 "title": "WhatsApp demand for an interior fit-out studio",
 "tag": "Meta Ads \u00b7 Click to WhatsApp",
 "cover": "assets/img/covers/lead-gen.svg",
 "lede": "Always-on click-to-WhatsApp and lead campaigns for an interior design, fit-out and landscaping business, spanning villa renovation, office interiors and landscaping. Thirty campaigns reached 315,185 people for AED 63.4K. Names are blurred for client confidentiality.",
 "desc": "Thirty click-to-WhatsApp interior fit-out campaigns on Meta reaching 315,185 people for AED 63.4K, with the Ads Manager report shown with names blurred.",
 "facts": [("Platform","Meta Ads, click-to-WhatsApp and lead forms"),
           ("Sector","Interior design, fit-out and landscaping"),
           ("Market","United Arab Emirates"),
           ("Confidentiality","Account and campaign names blurred")],
 "stats": [("30","Campaigns","Always-on"),
           ("315,185","Accounts reached","986,775 impressions"),
           ("AED 63.4K","Ad spend","Across the period"),
           ("AED 8.41","Cost per click","7,533 link clicks")],
 "brief": "A fit-out and landscaping studio needed a dependable stream of qualified enquiries straight into WhatsApp, where its sales conversations actually happen, across villa renovation, office interiors and landscaping work.",
 "did": ["Built click-to-WhatsApp campaigns alongside lead forms, so the cheaper mechanic could be found per service line rather than assumed.",
         "Ran thirty always-on campaigns covering villa renovation, office interiors and landscaping.",
         "Held link clicks at AED 8.41 across 986,775 impressions, with the strongest single campaign opening 562 WhatsApp conversations."],
 "shots": [("assets/img/results/fitout-whatsapp.jpg",
            "Meta Ads Manager campaigns view for an interior fit-out account, thirty click-to-WhatsApp campaigns, 315,185 reach, account and campaign names blurred",
            "Meta Ads Manager, messaging campaigns",
            "What you are looking at: thirty click-to-WhatsApp and lead campaigns with names blurred for confidentiality. The totals row reads 315,185 accounts reached, AED 63,355.93 spent, 986,775 impressions and 7,533 link clicks at AED 8.41.")],
 "result": "For a business that closes in chat, the win is conversations started, not clicks banked. Keeping thirty campaigns live across every service line meant the studio always had enquiries landing in WhatsApp at AED 8.41 a click, rather than the feast-and-famine of one campaign at a time.",
},
{
 "slug": "case-fitness-leads",
 "stitle": "Lean-budget gym membership leads in Dubai",
 "num": "Case 09",
 "kicker": "Meta Ads \u00b7 UAE fitness and personal training",
 "title": "Lean-budget membership leads for a fitness studio",
 "tag": "Meta Ads \u00b7 Lead generation",
 "cover": "assets/img/covers/lead-gen.svg",
 "lede": "Lead-form and click-to-WhatsApp campaigns for a Dubai fitness and personal-training studio, promoting membership and transformation offers. Fourteen campaigns on a lean AED 3.9K budget reached 66,817 people. Names are blurred for client confidentiality.",
 "desc": "Fourteen fitness lead campaigns on Meta reaching 66,817 people on an AED 3.9K budget, with the Ads Manager report shown with names blurred.",
 "facts": [("Platform","Meta Ads, lead forms and click-to-WhatsApp"),
           ("Sector","Fitness and personal training"),
           ("Market","Dubai, United Arab Emirates"),
           ("Confidentiality","Account and campaign names blurred")],
 "stats": [("14","Campaigns","Membership and offers"),
           ("66,817","Accounts reached","111,314 impressions"),
           ("AED 3.9K","Ad spend","Lean, always-on"),
           ("AED 7.17","Cost per click","538 link clicks")],
 "brief": "A boutique fitness and personal-training studio needed membership and transformation-offer leads on a small, steady budget, without a large monthly commitment, in a city where every gym is advertising the same offer.",
 "did": ["Ran lead forms and click-to-WhatsApp side by side to keep acquisition costs down on a deliberately small budget.",
         "Kept fourteen campaigns always-on around membership and transformation offers rather than burning budget on short bursts.",
         "Reached 66,817 people across 111,314 impressions, the strongest campaign bringing 55 form leads."],
 "shots": [("assets/img/results/fitness-leads.jpg",
            "Meta Ads Manager campaigns view for a fitness studio account, fourteen lead campaigns, 66,817 reach, account and campaign names blurred",
            "Meta Ads Manager, campaigns view",
            "What you are looking at: fourteen lead and messaging campaigns with names blurred for confidentiality. The totals row reads 66,817 accounts reached, 111,314 impressions and 538 link clicks at AED 7.17, on AED 3,855.03 of spend.")],
 "result": "Not every account is a big-budget account, and the discipline is the same. On under AED 4K, keeping the lead forms and WhatsApp running steadily beat spending the same money in a single push, and the studio kept a usable flow of membership enquiries all month.",
},
{
 "slug": "case-fragrance-ecom",
 "stitle": "Purchase-scaled fragrance e-commerce",
 "num": "Case 10",
 "kicker": "Meta Ads \u00b7 UAE fragrance and personal care",
 "title": "Purchase-scaled Meta campaigns for a fragrance brand",
 "tag": "Meta Ads \u00b7 Purchases",
 "cover": "assets/img/covers/ecom-meta.svg",
 "lede": "Purchase-optimised prospecting and retargeting for a fragrance and personal-care e-commerce brand. Forty-three campaigns at AED 55.5K spend held a 2.24x average ROAS, the best ad set at 5.47x. The source export is lower-resolution, though its totals row stays legible. Names are blurred for client confidentiality.",
 "desc": "Forty-three purchase campaigns for a fragrance e-commerce brand on Meta at a 2.24x average ROAS and 360 website purchases, with the report shown with names blurred.",
 "facts": [("Platform","Meta Ads, purchase optimisation"),
           ("Sector","Fragrance and personal care, e-commerce"),
           ("Market","United Arab Emirates"),
           ("Confidentiality","Account and campaign names blurred")],
 "stats": [("2.24&times;","Average ROAS","Across 43 campaigns"),
           ("5.47&times;","Top ad set","Best performer"),
           ("360","Website purchases","2,964 adds to cart"),
           ("AED 55.5K","Ad spend","Prospecting and retargeting")],
 "brief": "A fragrance and personal-care store needed purchase volume scaled across many campaigns without the return collapsing, in a category where creative and offer, not the media settings, drive most of the result.",
 "did": ["Ran purchase-optimised prospecting and retargeting across forty-three campaigns rather than a single catch-all campaign.",
         "Held a 2.24x average ROAS across the account, with the best ad set reaching 5.47x.",
         "Drove 360 website purchases and 2,964 adds to cart, reading return on a seven-day click window."],
 "shots": [("assets/img/results/fragrance-ecom.jpg",
            "Meta Ads Manager campaigns view for a fragrance e-commerce account, forty-three purchase campaigns, 2.24x average ROAS, account and campaign names blurred",
            "Meta Ads Manager, purchase campaigns",
            "What you are looking at: forty-three purchase campaigns with names blurred for confidentiality. The totals row reads AED 55,534.52 spent, a 2.24x average ROAS, 2,964 adds to cart and 360 website purchases. The export is lower-resolution, but the totals row stays legible.")],
 "result": "Forty-three campaigns holding a 2.24x average return is a portfolio result, not a single lucky winner: the spread from 2.0x to 5.47x is what lets spend move toward the sets that earn it. In fragrance, that discipline on creative and offer is the whole game.",
},
{
 "slug": "case-ga4-ecom",
 "stitle": "Meta ads holding an e-commerce store through 2026",
 "num": "Case 11",
 "kicker": "Meta Ads · UAE e-commerce",
 "title": "Holding a store on Meta through a disrupted 2026",
 "tag": "Meta Ads · E-commerce",
 "cover": "assets/img/covers/ecom-meta.svg",
 "lede": "A UAE Shopify store whose demand runs on Meta ads, read year-on-year in GA4. 2026 was a turbulent year across the Middle East and consumer spending softened with it — so rather than go dark, we kept the Meta program live and made it work harder. Purchases held and the funnel converted better than the year before. Brand, property and item IDs are blurred for client confidentiality.",
 "desc": "Meta-driven e-commerce for a UAE Shopify store through a disrupted 2026: purchases held year on year while view-to-purchase rose from 2.6% to 3.2% and add-to-cart from 10.8% to 13.3%, measured in GA4.",
 "facts": [("Platform","Meta Ads, measured in GA4 e-commerce purchases"),
           ("Market","United Arab Emirates · Shopify store"),
           ("Backdrop","A turbulent 2026 across the Middle East, softer demand"),
           ("Confidentiality","Brand, property and item IDs blurred")],
 "stats": [("3.2%","View-to-purchase rate","Up from 2.6% through a softer year"),
           ("13.3%","Add-to-cart rate","Up from 10.8% year on year"),
           ("1,208","Purchases, 2026 to date","Held against 1,357 in a full 2025"),
           ("69%","Revenue from top 5 SKUs","Where the Meta budget concentrated")],
 "brief": "2026 was a turbulent year across the Middle East, and consumer demand in the region softened with it. For a store that lives on paid acquisition, the easy call is to cut spend and wait it out. The brief was the opposite: keep the Meta program running, concentrate it on the products that convert, and defend the store's sales through the downturn rather than surrender the year.",
 "did": ["Kept Meta prospecting and retargeting live through the soft patch instead of cutting spend, so the store held presence while others pulled back.",
         "Concentrated budget on the hero SKUs — the top five products carry roughly two-thirds of revenue — rather than spreading it thin across the whole catalogue.",
         "Optimised to purchases and defended the mid-funnel: add-to-cart and checkout rates were watched weekly in GA4, and both held and then improved against the year before.",
         "Leaned back into spend as Q4 built, where 2026 shows the strongest demand peaks of either year — with December, the store's biggest month, still to land."],
 "shots": [("assets/img/results/ga4-ecom-2026.jpg",
            "GA4 e-commerce purchases by Item ID for 2026 year to date, a Meta-driven UAE Shopify store, with brand and item IDs blurred",
            "GA4 · 2026 year-to-date",
            "What you are looking at: the GA4 e-commerce purchases report for 1 January to 1 December 2026, measuring a store whose paid demand runs on Meta, with the brand, property and item IDs blurred. The totals row reads 38,124 items viewed, 5,057 added to cart, 1,208 purchased and AED 145,469.95 in item revenue — a 3.2% view-to-purchase rate and a 13.3% add-to-cart rate. December, historically the store's biggest month, is not yet in this window."),
           ("assets/img/results/ga4-ecom-2025.jpg",
            "GA4 e-commerce purchases by Item ID for the full 2025 calendar year, a Meta-driven UAE Shopify store, with brand and item IDs blurred",
            "GA4 · full-year 2025",
            "What you are looking at: the same report for the full 2025 calendar year, before the 2026 disruption. The totals row reads 52,488 items viewed, 5,690 added to cart, 1,357 purchased and AED 233,438.35 in item revenue — a 2.6% view-to-purchase rate and a 10.8% add-to-cart rate. The point of the comparison: in a harder 2026, fewer views converted at a higher rate and purchases held.")],
 "table": {"head": ["Metric","2025 (full year)","2026 (year-to-date)","Change"],
  "rows": [["Items viewed","52,488","38,124","−27%"],
           ["Items added to cart","5,690","5,057","−11%"],
           ["Items purchased","1,357","1,208","−11%"],
           ["Item revenue","AED 233,438","AED 145,470","−38%"],
           ["Add-to-cart rate","10.8%","13.3%","+2.5 pts"],
           ["View-to-purchase rate","2.6%","3.2%","+0.6 pts"],
           ["Cart-to-purchase rate","23.9%","23.9%","held"],
           ["<strong>Purchases per month</strong>","<strong>≈113</strong>","<strong>≈110</strong>","<strong>held</strong>"]],
  "note": "GA4 e-commerce purchases by Item ID; demand driven by Meta ads. The 2026 window is 1 January to 1 December — roughly eleven months against a full 2025, and before the store's peak December — so the rate rows, and purchases per month, are the fair read through a softer market."},
 "result": "2026 was a harder year to sell into. A turbulent regional backdrop softened consumer demand across the UAE, and it shows in the top line: fewer product views, smaller baskets, lower total revenue. What did not soften was the store's ability to convert. On Meta-driven traffic, view-to-purchase rose from 2.6% to 3.2% and add-to-cart from 10.8% to 13.3%, and purchases held at roughly 110 a month against 113 the year before — across eleven months, before the store's peak December lands. That is the justification for staying in-market through a downturn rather than going dark: the advertising kept the store selling and the funnel healthier than the year before, so when demand returns the account is already converting, not restarting from cold.",
},
]

ORDER = ["case-meta-leads","case-crm-closings","case-meta-ecom","case-google-ads","case-klaviyo","case-tiktok-leads","case-highered-leads","case-fitout-whatsapp","case-fitness-leads","case-fragrance-ecom","case-ga4-ecom"]
BY_SLUG = {c["slug"]: c for c in CASES}

NAV = """      <div class="has-menu">
        <a class="menu-top" href="/services/">Services</a>
        <div class="menu" role="group" aria-label="Services">
          <a href="/services/meta-ads-management"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/></svg>Meta ads</a>
          <a href="/services/google-ads-management"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M15.8 15.8 20.5 20.5"/></svg>Google Ads</a>
          <a href="/services/tiktok-ads-management"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="M10.5 9.5 15 12l-4.5 2.5Z"/></svg>TikTok ads</a>
          <a href="/services/linkedin-ads-management"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 20.5 7.5 12 12 3.5 7.5Z"/><path d="M3.5 12 12 16.5 20.5 12"/><path d="M3.5 16.5 12 21l8.5-4.5"/></svg>LinkedIn ads</a>
          <a href="/services/creative-direction-production"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.2 13.7 9l5.8 1.7-5.8 1.7L12 18.2l-1.7-5.8L4.5 10.7 10.3 9Z"/><path d="M18.5 16.5l.7 2.3 2.3.7-2.3.7-.7 2.3-.7-2.3-2.3-.7 2.3-.7Z"/></svg>Creative direction</a>
          <a href="/services/conversion-tracking-ga4"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M6 8.5v3a2 2 0 0 0 2 2h2.2M18 8.5v3a2 2 0 0 1-2 2h-2.2"/></svg>Tracking &amp; GA4</a>
          <a href="/services/email-lifecycle-klaviyo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.4 7 12 13l8.6-6"/></svg>Lifecycle &amp; email</a>
          <a href="/services/photography-video-production"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 8.5h3.2l1.6-2.4h7.4l1.6 2.4h3.2v10h-17Z"/><circle cx="12" cy="13" r="3.6"/></svg>Photo &amp; video</a>
          <a href="/services/fractional-performance-lead"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 20h17"/><path d="M6.5 20v-5M11 20v-9M15.5 20v-4M20 20V6.5"/></svg>Performance lead</a>
          <a href="/services/fractional-cmo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M15 9l-1.8 4.2L9 15l1.8-4.2Z"/></svg>Fractional CMO</a>
          <a class="menu-all" href="/services/">All services<span class="arrow" aria-hidden="true">&rarr;</span></a>
        </div>
      </div>
      <a href="/work">Work</a>
      <a href="/#clients">Clients</a>
      <a href="/#credentials">Credentials</a>
      <a href="/about">About</a>
      <a href="/#contact">Contact</a>"""


def dims(src):
    """Intrinsic width and height, so the browser reserves the space before the file lands."""
    try:
        from PIL import Image
        with Image.open(os.path.join(ROOT, src)) as im:
            return ' width="%d" height="%d"' % im.size
    except Exception:
        return ''


def picture(src, alt, cls="", extra=""):
    webp = os.path.splitext(src)[0] + ".webp"
    tag = f'<img src="{src}" alt="{html.escape(alt)}"{dims(src)} {extra} loading="lazy" decoding="async">'
    if os.path.exists(os.path.join(ROOT, webp)):
        return f'<picture><source srcset="{webp}" type="image/webp">{tag}</picture>'
    return tag


def build(case):
    i = ORDER.index(case["slug"])
    nxt = BY_SLUG[ORDER[(i + 1) % len(ORDER)]]
    prv = BY_SLUG[ORDER[(i - 1) % len(ORDER)]]

    stats = "\n".join(
        f'      <div><div class="v metric">{v}</div><div class="l">{l}</div><div class="c">{c}</div></div>'
        for v, l, c in case["stats"])
    facts = "\n".join(f'        <div><span class="k">{k}</span><span>{v}</span></div>' for k, v in case["facts"])
    did = "\n".join(f'        <li><span>{d}</span></li>' for d in case["did"])

    shots = []
    for src, alt, cap, what in case["shots"]:
        exists = os.path.exists(os.path.join(ROOT, src))
        media = (f'<button class="shot-img" type="button" data-zoom="{src}" aria-label="Open this report full size">'
                 f'{picture(src, alt)}</button>') if exists else (
                 '<div class="shot-missing"><span>Report image to be added</span></div>')
        opener = (f'<button class="shot-open" type="button" data-zoom="{src}">Open full size</button>'
                  if exists else '')
        shots.append(f"""      <figure class="shot">
        {media}
        <figcaption><span class="cap">{cap}</span><span class="what">{what}</span>{opener}</figcaption>
      </figure>""")
    shots = "\n".join(shots)

    numbers_section = ""
    if case.get("table"):
        t = case["table"]
        NC = ' class="n"'
        head = "".join("<th%s>%s</th>" % (NC if i else "", h) for i, h in enumerate(t["head"]))
        rows = "\n".join("<tr>" + "".join(
            "<td%s>%s</td>" % (NC if i else "", c) for i, c in enumerate(r)) + "</tr>" for r in t["rows"])
        numbers_section = f"""    <section class="cs-numbers reveal" aria-labelledby="numbers-{case['slug']}">
      <h2 id="numbers-{case['slug']}">The numbers</h2>
      <div class="table-wrap">
        <table class="case-table">
          <thead><tr>{head}</tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
      <p class="small">{t['note']}</p>
    </section>
"""

    crumbs = {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Results", "item": SITE + "#work"},
        {"@type": "ListItem", "position": 3, "name": case["stitle"], "item": SITE + case["slug"]}
      ]
    }
    ld = {
      "@context": "https://schema.org",
      "@type": "Article",
      "headline": case["title"],
      "description": case["desc"],
      "author": {"@type": "Person", "@id": SITE + "#isuru", "name": "Isuru Marasinghe", "url": SITE},
      "publisher": {"@type": "Person", "@id": SITE + "#isuru", "name": "Isuru Marasinghe", "url": SITE},
      "image": SITE + "assets/img/og-cover.jpg",
      "mainEntityOfPage": SITE + case["slug"],
      "inLanguage": "en",
      "about": [case["kicker"].split(" · ")[0], case["kicker"].split(" · ")[-1]],
    }
    _market = next((v for k, v in case["facts"] if k.startswith("Market")), "United Arab Emirates")
    ld["contentLocation"] = {"@type": "Place", "name": _market}

    return f"""<!doctype html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-307CN46RYD"></script>
<script src="assets/js/analytics.js" defer></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{case['stitle']} — Isuru Marasinghe</title>
<meta name="google-site-verification" content="DIW5ROwDRpi_2F6pmTCKQRL050cAkq0UAVs_hDUr6RQ" />
<meta name="description" content="{html.escape(case['desc'])}">
<meta name="author" content="Isuru Marasinghe">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{SITE}{case['slug']}">
<meta property="og:url" content="{SITE}{case['slug']}">
<meta property="og:site_name" content="Isuru Marasinghe">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{case['stitle']} — Isuru Marasinghe">
<meta property="og:description" content="{html.escape(case['desc'])}">
<meta property="og:type" content="article">
<meta property="og:image" content="{SITE}assets/img/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Isuru Marasinghe, full stack digital marketer, with USD 4.5M+ ad spend managed and USD 61.5M+ in revenue generated">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{case['stitle']} — Isuru Marasinghe">
<meta name="twitter:description" content="{html.escape(case['desc'])}">
<meta name="twitter:image" content="{SITE}assets/img/og-cover.jpg">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="favicon.ico" sizes="48x48 32x32 16x16">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="favicon-96x96.png">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/HankenGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/InstrumentSans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script type="application/ld+json">
{json.dumps(ld, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(crumbs, indent=2)}
</script>
</head>
<body>

<header class="top">
  <div class="wrap top-inner">
    <a class="mark" href="/" aria-label="Isuru Marasinghe, back to the home page"><img src="assets/img/wordmark.svg" alt="Isuru Marasinghe" width="661" height="152"></a>
    <nav class="nav" id="site-nav" aria-label="Sections">
{NAV}
    </nav>
    <div class="top-actions">
      <a class="btn btn-primary btn-sm" href="https://calendly.com/isurumarasinghe/30min" target="_blank" rel="noopener">Book a call</a>
      <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>

<main id="top">

<article class="casestudy">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="/work">Work</a><span aria-hidden="true">/</span><span>{case['num']}</span></nav>

    <header class="cs-head split-head reveal">
      <div class="t">
        <span class="eyebrow">{case['num']} · {case['kicker']}</span>
        <h1>{case['title']}</h1>
      </div>
      <div class="d">
        <p class="lede">{case['lede']}</p>
      </div>
    </header>

    <div class="statbar case-stats reveal">
{stats}
    </div>

    <div class="cs-grid">
      <section class="cs-copy reveal">
        <h2>The brief</h2>
        <p>{case['brief']}</p>
        <h2>What I did</h2>
        <ul class="ticks">
{did}
        </ul>
      </section>
      <aside class="cs-facts reveal" aria-label="Account details">
{facts}
      </aside>
    </div>

    <section class="cs-evidence reveal" aria-labelledby="evidence-{case['slug']}">
      <h2 id="evidence-{case['slug']}">The report behind it</h2>
      <p class="lede">Taken from the platform exactly as exported. Click any report to open it full size.</p>
{shots}
    </section>

{numbers_section}
    <section class="cs-result reveal">
      <h2>What it means</h2>
      <p>{case['result']}</p>
    </section>

    <nav class="cs-nav reveal" aria-label="More cases">
      <a class="prev" href="/{prv['slug']}"><span class="num">{prv['num']}</span><span>{prv['title']}</span></a>
      <a class="next" href="/{nxt['slug']}"><span class="num">{nxt['num']}</span><span>{nxt['title']}</span></a>
    </nav>

    <div class="cs-cta reveal">
      <div>
        <h2>Want numbers like these on your account?</h2>
        <p class="lede">Book a 30-minute call and I will tell you what I would change first, whether or not we work together.</p>
      </div>
      <div class="row">
        <a class="btn btn-primary" href="https://calendly.com/isurumarasinghe/30min" target="_blank" rel="noopener">Book a discovery call</a>
        <a class="btn btn-ghost" href="/work">All case studies</a>
      </div>
    </div>
  </div>
</article>

</main>

<div class="wa" id="wa-widget">
  <a class="wa-btn" id="wa-btn" href="https://wa.me/971529127002?text=Hi%20Isuru%2C%20I%27d%20like%20to%20talk%20about%20a%20project." target="_blank" rel="noopener" aria-label="Chat with Isuru Marasinghe on WhatsApp">
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-1 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>
  </a>
</div>

<footer>
  <div class="wrap foot-grid">
    <div class="foot-col wide">
      <span class="h">Services</span>
      <div class="foot-split">
      <a href="/services/meta-ads-management">Meta ads</a>
      <a href="/services/google-ads-management">Google Ads</a>
      <a href="/services/tiktok-ads-management">TikTok ads</a>
      <a href="/services/linkedin-ads-management">LinkedIn ads</a>
      <a href="/services/creative-direction-production">Creative direction</a>
      <a href="/services/conversion-tracking-ga4">Tracking & GA4</a>
      <a href="/services/email-lifecycle-klaviyo">Lifecycle & email</a>
      <a href="/services/photography-video-production">Photo & video</a>
      <a href="/services/fractional-performance-lead">Performance lead</a>
      <a href="/services/fractional-cmo">Fractional CMO</a>
      <a href="/services/">All services</a>
      </div>
    </div>
    <div class="foot-col">
      <span class="h">Work</span>
      <a href="/work">Case studies</a>
      <a href="/#clients">Clients</a>
      <a href="/#testimonials">Testimonials</a>
      <a href="/#credentials">Credentials</a>
      <a href="/#process">How I work</a>
      <a href="/about">About Isuru</a>
    </div>
    <div class="foot-col">
      <span class="h">Contact</span>
      <a href="mailto:hello@isurumarasinghe.com">hello@isurumarasinghe.com</a>
      <a href="https://calendly.com/isurumarasinghe/30min" target="_blank" rel="noopener">Book a discovery call</a>
      <a href="https://wa.me/971529127002" target="_blank" rel="noopener">WhatsApp &middot; +971 52 912 7002</a>
      <a href="https://www.linkedin.com/in/isuru-marasinghe/" target="_blank" rel="noopener">LinkedIn</a>
      <a href="/#contact">Send an inquiry</a>
      <span class="q">Dubai, UAE &middot; working worldwide</span>
    </div>
  </div>
  <div class="wrap foot">
    <span>© 2026 Isuru Marasinghe · Full Stack Digital Marketer</span>
    <span class="links">
      <a class="soc" href="https://www.linkedin.com/in/isuru-marasinghe/" target="_blank" rel="noopener me" aria-label="Isuru Marasinghe on LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4v11H3v-11Zm6.5 0h3.83v1.5h.05c.53-.95 1.84-1.95 3.78-1.95 4.04 0 4.79 2.5 4.79 5.76v5.69h-4v-5.05c0-1.2-.02-2.75-1.73-2.75-1.73 0-2 1.31-2 2.66v5.14h-4v-11Z"/></svg></a>
      <a class="soc" href="https://www.facebook.com/isurupm" target="_blank" rel="noopener me" aria-label="Isuru Marasinghe on Facebook" title="Facebook"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 12.06C22 6.5 17.52 2 12 2S2 6.5 2 12.06c0 5.02 3.66 9.18 8.44 9.94v-7.03H7.9v-2.91h2.54V9.85c0-2.52 1.49-3.91 3.77-3.91 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.78-1.63 1.57v1.89h2.78l-.45 2.91h-2.33V22c4.78-.76 8.44-4.92 8.44-9.94Z"/></svg></a>
      <a class="soc" href="https://www.instagram.com/x_isuru_x/" target="_blank" rel="noopener me" aria-label="Isuru Marasinghe on Instagram" title="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1.2" fill="currentColor" stroke="none"/></svg></a>
      <a href="/">Home</a></span>
  </div>
</footer>

<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def _first_sentence(t):
    m = re.split(r"(?<=[.!?])\s", t, 1)
    return m[0]


def work_hub():
    """A hub page listing every case, reusing the real header and footer."""
    sample = build(CASES[0])
    header = sample[sample.index('<header class="top">'):sample.index('</header>') + len('</header>')]
    tail = sample[sample.index('<div class="wa"'):]

    tiles = []
    for d, slug in enumerate(ORDER):
        c = BY_SLUG[slug]
        sector = c["kicker"].split(" · ")[-1]
        kpis = "".join(
            f'<div><div class="v metric">{v}</div><div class="l">{l}</div></div>'
            for v, l, _c in c["stats"][:3])
        dd = f' data-d="{(d % 4) * 60}"' if d % 4 else ""
        tiles.append(
            f'      <a class="tile reveal" href="/{slug}"{dd}>\n'
            f'        <div class="cover"><img loading="lazy" src="{c["cover"]}" '
            f'alt="{html.escape(sector)} case study by Isuru Marasinghe" width="400" height="300" decoding="async">'
            f'<span class="tag">{c["tag"]}</span></div>\n'
            f'        <div class="body">\n'
            f'          <div class="kicker"><span class="eyebrow">{sector}</span><span class="num">{c["num"]}</span></div>\n'
            f'          <h3>{c["title"]}</h3>\n'
            f'          <p>{html.escape(_first_sentence(c["lede"]))}</p>\n'
            f'          <div class="kpis">{kpis}</div>\n'
            f'          <div class="more"><span>Read the case study</span><span class="arrow" aria-hidden="true">&rarr;</span></div>\n'
            f'        </div>\n'
            f'      </a>')
    tiles = "\n".join(tiles)

    items = {
      "@context": "https://schema.org", "@type": "CollectionPage",
      "@id": SITE + "work#page", "url": SITE + "work",
      "name": "Case studies and results — Isuru Marasinghe",
      "about": {"@id": SITE + "#isuru"},
      "mainEntity": {"@type": "ItemList", "numberOfItems": len(ORDER),
        "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "url": SITE + s_,
           "name": BY_SLUG[s_]["title"]} for i, s_ in enumerate(ORDER)]},
    }
    crumbs = {
      "@context": "https://schema.org", "@type": "BreadcrumbList",
      "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Work", "item": SITE + "work"}]}

    desc = ("Eleven digital marketing case studies by Isuru Marasinghe from live Meta, Google, TikTok and "
            "Klaviyo accounts and a CRM in Dubai and the UAE: lead generation, e-commerce purchases and lifecycle, each with the platform report.")
    ld1 = json.dumps(items, indent=2)
    ld2 = json.dumps(crumbs, indent=2)
    return f"""<!doctype html>
<html lang="en">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-307CN46RYD"></script>
<script src="assets/js/analytics.js" defer></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Digital Marketing Case Studies &amp; Results | Isuru Marasinghe</title>
<meta name="google-site-verification" content="DIW5ROwDRpi_2F6pmTCKQRL050cAkq0UAVs_hDUr6RQ" />
<meta name="description" content="{desc}">
<meta name="author" content="Isuru Marasinghe">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{SITE}work">
<meta property="og:url" content="{SITE}work">
<meta property="og:site_name" content="Isuru Marasinghe">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="Digital Marketing Case Studies &amp; Results | Isuru Marasinghe">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}assets/img/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Digital Marketing Case Studies &amp; Results | Isuru Marasinghe">
<meta name="twitter:description" content="{desc}">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="favicon.ico" sizes="48x48 32x32 16x16">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="favicon-96x96.png">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/HankenGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/InstrumentSans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script type="application/ld+json">
{ld1}
</script>
<script type="application/ld+json">
{ld2}
</script>
</head>
<body>

{header}

<main id="top">
<section class="section work-hub">
  <div class="wrap">
    <div class="sec-head reveal">
      <div class="t"><span class="num">Case studies</span><h1 id="work-title">Selected work and results</h1></div>
      <p class="lede">Eleven digital marketing case studies from live Meta, Google, TikTok and Klaviyo accounts and a CRM, mostly for brands in Dubai and across the UAE, spanning lead generation, e-commerce and lifecycle. Each opens a full write-up with the platform report behind it. Figures in USD unless marked AED, converted at the pegged 3.6725; client, account and campaign names are withheld or blurred for confidentiality.</p>
    </div>
    <div class="work">
{tiles}
    </div>
    <div class="cs-cta reveal">
      <div>
        <h2>Want numbers like these on your account?</h2>
        <p class="lede">Book a 30-minute call and I will tell you what I would change first, whether or not we work together.</p>
      </div>
      <div class="row">
        <a class="btn btn-primary" href="https://calendly.com/isurumarasinghe/30min" target="_blank" rel="noopener">Book a discovery call</a>
        <a class="btn btn-ghost" href="/about">About Isuru</a>
      </div>
    </div>
  </div>
</section>
</main>
{tail}"""


if __name__ == "__main__":
    for c in CASES:
        path = os.path.join(ROOT, c["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(build(c))
        print("wrote", c["slug"] + ".html")
    with open(os.path.join(ROOT, "work.html"), "w", encoding="utf-8") as f:
        f.write(work_hub())
    print("wrote work.html")
