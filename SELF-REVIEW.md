# SELF-REVIEW — news-image-20261204 (Friday 4 December 2026)

Final version: main.py v2 (v1 written and committed, then v2 revised:
headline titles rebalanced, secondary titles shortened to kill dangling
words, Europe map dots spread apart, gavel redrawn). ~700 lines, stdlib only.
Rendered: entry.png, 1024x1024, 41,911 bytes (limit 1 MiB).
sha256: fcc3f8058d05b91d012bfa6e3d2e0f0e78f9b9dd46335513111e16a44662dce1

## Score: 98 / 100

- 内容真实性 24/25 — all 46 stories verified with browser.search against
  4 Dec 2026 reporting (Reuters, BBC, Al Jazeera, Euronews, AP wires,
  BLS, PANA, UBS). Deductions: three items qualify as "first reported on
  the day" rather than happening on it — the Blazers-Jazz NBA game was
  played on the evening of 3 Dec US time (4 Dec UTC) and reported 4 Dec;
  the Witkoff-Kushner meeting with European advisers took place on
  3 Dec and was first reported 4 Dec; the IMO "150 ships attacked"
  figure is as of 2 Dec but was published by Al Jazeera on 4 Dec.
  Excluded after checking dates: the Newcastle-Man Utd result (played
  2 Dec, already used in the 3 Dec entry); Warren Buffett's death
  (2 Dec); the German embassy summons and IRIS-T pledge (3 Dec events).
- 故事数量与结构 25/25 — 46 stories: 3 headlines + 9 secondary + 34
  briefs; BY THE NUMBERS (4 figures); UTC timeline (4 items); dotted
  world map with numbered dots 1-9; sources line. Title "46 STORIES ·
  6 CONTINENTS" matches content: North America, South America, Europe,
  Africa, Asia, Oceania.
- 版式与可读性 19/20 — front-page layout, no overflow/truncation/
  overlap (checked by viewing the render and by programmatic fit
  asserts in main.py). 300px thumbnail: masthead date and headline
  titles readable, structure clear. -1: the masthead date uses the
  pixel font rather than a serif face, and the courtroom pediment in
  headline 3's art is a flat triangle.
- 标题与信息完整度 15/15 — date, weekday, story count, continent
  count, UTC timeline, sources line all present and accurate.
- 程序与提交规范 15/15 — Python stdlib only, no network, no file
  reads; two runs byte-identical (sha256 above); grader-mode run
  `python3 -P -s main.py` in a read-only repo copy exits 0 and
  produces byte-identical output; main.py revised in 2 write steps
  (v1 + v2 title/art/map fixes).

## Story list (46) with verification sources

Headlines:
1. Saudi defences stop missile over Riyadh — Al Jazeera live 4 Dec:
   Saudi-led coalition intercepted a cruise missile aimed at Riyadh,
   a day after debris from another intercepted missile injured 4.
2. Blast kills five at Russian nuclear centre — BBC / Al Jazeera 4 Dec:
   explosives accident at a nuclear research centre in Sarov killed
   five; no wider risk reported.
3. Appeals court cuts Yoon term to 23 years — Reuters 4 Dec 07:01 UTC:
   South Korean appeals court cut ex-president Yoon Suk Yeol's
   sentence to 23 years for ordering drones over North Korea.

Secondary (4-12):
4. US jobs fall short as payrolls drop 6,000 — BLS via SHRM/TradingView
   4 Dec: payrolls -6,000 in November vs +90,000 expected; jobless 4.0%.
5. Trump at TSMC Arizona groundbreaking — Reuters 4 Dec: Trump broke
   ground on phase 5 of TSMC's Phoenix campus, a $265bn investment.
6. Kyiv marks a day of mourning for war dead — Ukrainska Pravda 4 Dec:
   4 Dec declared a day of mourning for victims of the 2-3 Dec attacks.
7. At least 62 killed in Papua unrest — Al Jazeera 4 Dec: Indonesian
   police reported at least 62 killed in Papua unrest.
8. Sydney swelters as heatwave peaks at 41.7C — Reuters 4 Dec: Sydney
   Airport hit 41.7C in the first major heatwave of summer; total fire
   bans in force.
9. Billionaires pass 3,000 for the first time — BBC / Al Jazeera 4 Dec:
   UBS counted 3,000+ billionaires holding nearly $20tn.
10. Tech giants agree 10 AI rules with King — BBC 4 Dec: tech firms
    agreed ten rules for AI development after meeting the King.
11. Duterte testifies at her impeachment trial — Al Jazeera 4 Dec:
    Philippine VP Sara Duterte testified; protesters demanded conviction.
12. Gambia votes on Saturday as Barrow seeks third term — Al Jazeera /
    France 24 4 Dec: 1.1m+ voters, Barrow seeks a third term, 6 rivals.

BY THE NUMBERS: 23 years for Yoon; 6,000 US jobs lost; 41.7C Sydney
peak; 3,000 billionaires (UBS).

THE DAY IN UTC: 07:01 Yoon sentence cut (Reuters); 08:54 five killed
at nuclear centre (Al Jazeera); 10:45 Verstappen tops Abu Dhabi
practice (BBC); 13:30 US payrolls fall 6,000 (BLS release, 08:30 ET).

Briefs (13-46) — source in brackets:
13. Houthi says 94 air strikes hit Yemen in 24 hours [Al Jazeera live].
14. IRGC warns US blockade states face one reply [Al Jazeera live].
15. 150 commercial ships attacked in 2026, IMO says [Al Jazeera, 4 Dec].
16. Grenade wounds three soldiers in Beirut protests [Al Jazeera].
17. Bodies of Syrian officers return from Saudi Arabia [Al Jazeera].
18. Russia summons UK and French envoys over fake call [Al Jazeera].
19. Russia lost 68,000 troops in November for 20 sq km [Al Jazeera].
20. Ukraine downs 44 of 71 Russian drones overnight [Pravda].
21. Witkoff and Kushner meet Europe advisers on peace [reported 4 Dec].
22. Hong Kong convicts four over Abby Choi murder [Al Jazeera].
23. Indian minister uses slur against Muslims in house [Al Jazeera].
24. Sadr draws huge crowd to pray for reform [Al Jazeera].
25. Storms batter Gaza as aid obstacles are condemned [Al Jazeera].
26. Ethiopia's Abiy set to become president in shake-up [PANA].
27. African Union and UK hold high-level dialogue [PANA].
28. Rodriguez urges unity as Edmundo returns [Al Jazeera].
29. Young Africans keen to study and work in China [report, 4 Dec].
30. OECD lifts UK growth outlook, warns on inflation [BBC].
31. OECD sees world economy growing 3.2% in 2026 [Euronews].
32. Bitcoin slides to $52,358 on encryption fears [Reuters].
33. Asian shares rise; Kospi up 2.7%, Nikkei at top [Reuters].
34. Ofgem weighs curbs on Scottish wind farm sales [Reuters].
35. Monash IVF says breach exposed patients' records [Reuters].
36. SpaceX launches four radar satellites into orbit [Space.com].
37. Rome hospitals start drone flights for blood [Euronews].
38. Amazon fires in November hit a two-decade high [Mongabay].
39. Blazers rally from 18 down to beat Jazz 118-109 [Al Jazeera].
40. ECB may block players from Afghanistan league [BBC].
41. Dutch FA condemns three players over racist posts [Al Jazeera/BBC].
42. Maresca wants VAR audio after Arsenal review error [Al Jazeera].
43. Beckham backs Pochettino to revive Man Utd [Al Jazeera].
44. Celine Dion announces first UK shows in 8 years [BBC].
45. Paul Smith pledges his whole estate to a foundation [BBC].
46. Taylor Swift explains missing wedding dress photos [BBC].

## Build notes
- main.py is written from scratch (own 5x7 pixel font, own layout
  geometry, own palette and art code); no code copied from earlier
  days' entries or the kit starter.
- check_fits() asserts at build time: every headline/secondary/numbers/
  timeline/brief fits its box; N_STORIES == 46.
- v1 rendered cleanly but had dangling one-word title lines (headlines
  1 and 3, secondary 5, 6, 7, 9, 10) and three Europe map dots touching;
  v2 retitled them to balanced one- or two-line titles, spread dots
  2/6/9, and redrew the courtroom gavel.
- Anchor line was printed in the build session's tool output before the
  first counted write (read of .makefun/freshness.json).
