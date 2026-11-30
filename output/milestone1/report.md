# Milestone 1 report: Puumarket

## Store catalog

- Product URLs listed in sitemaps: 9,169
- Product pages read: 9,150
- Pages that failed: 19
- Products with a price: 9,038
- Products with a sale price: 3,552
- Products with price on request only: 112

## Matching against the reference list

- Reference products: 828
- Exact match (prices filled): 444
- Needs review: 154
- No exact match: 212
- Not sold: 18
- Blocked: 0
- Prices collected: 629

## Runtime and operating cost (measured)

- Crawl: 2026-11-29T16:33:27Z to 2026-11-29T20:58:54Z
- Crawl runtime: 3 h 52 min
- Matching runtime: 7.4 s
- HTTP requests: 9,202
- Data downloaded: 1.9 GiB
- Paid services used: none (no proxies, no paid APIs); one request at a time

## Missing records

### Reference products without an exact match (384)

code | status | closest store product | reason
--- | --- | --- | ---
EH24-000001 | No exact match | Höövelpruss PHL 45x45x3000mm | different model words (höövelmaterjal vs höövelpruss, phl); dimensions differ ([(45.0, 95.0, 3000.0)] vs [(45.0, 45.0, 3000.0)]); titles differ (similarity 47)
EH24-000007 | Needs review | Vaheseinaplaat ELEMENT 100 | store title adds: vaheseinaplaat
EH24-000008 | Needs review | Vaheseinaplaat ELEMENT 150 | store title adds: vaheseinaplaat
EH24-000009 | Needs review | Vaheseinaplaat ELEMENT 50 | store title adds: vaheseinaplaat
EH24-000010 | Needs review | Vaheseinaplaat ELEMENT 75 | store title adds: vaheseinaplaat
EH24-000011 | Needs review | Kergplokk HARD 300 | different model words (universal vs hard)
EH24-000015 | No exact match | Plokk murtud 95x190x390mm | brand is not Columbia Kivi (Columbia-kivi); different model words (columbia, hp, kivi, otstega, siledate vs murtud); dimensions differ ([(90.0, 190.0, 390.0)] vs [(95.0, 190.0, 390.0)])
EH24-000016 | Needs review | Silikaattellis 65x120x250mm (192tk) | reference brand unverified; store title lacks: silroc, valge; store title mentions 192 pcs per pack/pallet
EH24-000017 | No exact match | Silikaattellis 65x120x250mm (192tk) | titles differ (similarity 44)
EH24-000018 | No exact match | Plokk murtud 95x190x390mm | brand is not Columbia Kivi (Columbia-kivi); different model words (columbia, uplokk vs murtud); dimensions differ ([(190.0, 190.0, 390.0)] vs [(95.0, 190.0, 390.0)])
EH24-000019 | No exact match | Plokk murtud 95x190x390mm | brand is not Columbia Kivi (Columbia-kivi); different model words (columbia, uplokk vs murtud); dimensions differ ([(240.0, 190.0, 390.0)] vs [(95.0, 190.0, 390.0)])
EH24-000021 | Needs review | Taldmiku plokk 490mm | word forms differ (taldmikuplokk vs taldmiku); titles only partly similar (65)
EH24-000022 | Needs review | Kergplokk Efekt 3 MPA 100mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (58)
EH24-000023 | Needs review | Kergplokk Efekt 3 MPA 150mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (58)
EH24-000024 | Needs review | Kergplokk Efekt 3 MPA 200mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (58)
EH24-000025 | Needs review | Kergplokk Efekt 3 MPA 250mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (58)
EH24-000026 | Needs review | Kergplokk Efekt 3 MPA 300mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (62)
EH24-000027 | Needs review | Kergplokk Efekt 5 MPA 100mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (58)
EH24-000028 | Needs review | Kergplokk Efekt 5 MPA 150mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (62)
EH24-000029 | Needs review | Kergplokk Efekt 5 MPA 200mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (58)
EH24-000030 | Needs review | Kergplokk Efekt 5 MPA 250mm | different model words (liitega, tapp vs efekt, mpa); titles only partly similar (62)
EH24-000032 | No exact match | Ehitusplaat Wedi 12,5x600x2500mm | brand is not Tycroc (Wedi); dimensions differ ([(2500.0, 600.0, 12.0)] vs [(12.5, 600.0, 2500.0)])
EH24-000033 | No exact match | Fassaadilaud Spa-Panel (146) 140x15x3000 valge | brand is not Cedral Classic (Onewood); different model words (cedral, classic, struktuur vs panel, spa); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(140.0, 15.0, 3000.0)])
EH24-000034 | No exact match | Fassaadilaud Spa-Panel (146) 140x15x3000 tumepruun | brand is not Cedral Classic (Onewood); different model words (cedral, classic, mineraal, struktuur, õrn vs panel, spa, tumepruun); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(140.0, 15.0, 3000.0)])
EH24-000035 | Needs review | Tsementplaat Aquapanel Indoor 12,5x900x2400mm | different model words (fassaadiplaat vs indoor, tsementplaat); pack size 2.16 m² not stated by store; titles only partly similar (57)
EH24-000036 | No exact match | Tsementkiudplaat Swisspearl Sauna 9x1200x1275mm grafiithall | different model words (fassaadiplaat, permabase vs grafiithall, sauna, tsementkiudplaat); dimensions differ ([(12.5, 900.0, 1800.0)] vs [(9.0, 1200.0, 1275.0)])
EH24-000037 | No exact match | Veekindel vineer I F/F mänd  21X1250X2500mm | different model words (lamineeritud vs veekindel); dimensions differ ([(10.0, 1250.0, 2500.0)] vs [(21.0, 1250.0, 2500.0)])
EH24-000038 | Needs review | Niiskuskindel vineer C+/C mänd 15x1250x2500mm | reference brand unverified; different model words (lamineeritud vs niiskuskindel, plus); titles only partly similar (57)
EH24-000039 | Needs review | Niiskuskindel vineer C+/C mänd 18x1250x2500mm | reference brand unverified; different model words (lamineeritud vs niiskuskindel, plus); titles only partly similar (57)
EH24-000040 | Needs review | Veekindel vineer I F/F mänd  21X1250X2500mm | reference brand unverified; different model words (lamineeritud vs veekindel); titles only partly similar (64)
EH24-000041 | No exact match | Puitlaastplaat niiskuskindel P5 12x1200x2500mm | dimensions differ ([(20.0, 600.0, 2600.0)] vs [(12.0, 1200.0, 2500.0)])
EH24-000078 | No exact match | OSB plaat Firestop 16x625x2500mm | dimensions differ ([(12.0, 1250.0, 2500.0)] vs [(16.0, 625.0, 2500.0)])
EH24-000079 | No exact match | OSB plaat Firestop 16x625x2500mm | dimensions differ ([(22.0, 1250.0, 2500.0)] vs [(16.0, 625.0, 2500.0)])
EH24-000080 | Needs review | OSB plaat 12x1250x2500mm | reference brand unverified; store title lacks: punn; store title lacks model code osb3
EH24-000081 | Needs review | OSB plaat 18x1250x2500mm | reference brand unverified; store title lacks: punn; store title lacks model code osb3
EH24-000082 | No exact match | Kipskiudplaat 12,5x1200x2700mm | different model words (kõva, puitkiudplaat vs kipskiudplaat); dimensions differ ([(3.2, 1220.0, 2440.0)] vs [(12.5, 1200.0, 2700.0)])
EH24-000083 | No exact match | Kipskiudplaat 18x1200x3000mm | different model words (mdf, puitkiudplaat vs kipskiudplaat); dimensions differ ([(8.0, 690.0, 933.0)] vs [(18.0, 1200.0, 3000.0)])
EH24-000084 | No exact match | Kipskiudplaat 12,5x1200x2700mm | different model words (pkp, puitkiudplaat vs kipskiudplaat); dimensions differ ([(3.2, 1220.0, 1220.0)] vs [(12.5, 1200.0, 2700.0)])
EH24-000090 | No exact match | Puitlaastplaat eritugev P6 22x1200x2500mm | different model words (forestia vs eritugev); dimensions differ ([(22.0, 620.0, 2420.0)] vs [(22.0, 1200.0, 2500.0)]); model codes differ (p6, tg4 vs p6)
EH24-000091 | Needs review | OSB plaat 18x1250x2500mm | brand not stated by store (expected Kronospan); word forms differ (puitlaastplaat vs plaat); store title lacks model code osb3; titles only partly similar (67)
EH24-000092 | No exact match | Puitlaastplaat niiskuskindel P5 12x1200x2500mm | different model words (osb vs niiskuskindel); dimensions differ ([(18.0, 500.0, 1250.0)] vs [(12.0, 1200.0, 2500.0)]); model codes differ (osb3 vs p5)
EH24-000093 | Needs review | OSB plaat 15x1250x2500mm | brand not stated by store (expected Kronospan); word forms differ (puitlaastplaat vs plaat); store title lacks model code osb3, tg4; titles only partly similar (58)
EH24-000094 | Needs review | OSB plaat soonega 22x625x2500mm | brand not stated by store (expected Kronospan); store title adds: soonega; store title lacks model code osb3, tg4; titles only partly similar (56)
EH24-000100 | Needs review | Puitlaastplaat niiskuskindel P5 18x600x2500mm 4-soonega | store title and attributes disagree on size ((18.0, 600.0, 2500.0) vs (12.0, 600.0, 2400.0))
EH24-000103 | No exact match | Puitlaastplaat niiskuskindel P5 12x1200x2500mm | dimensions differ ([(16.0, 1200.0, 2600.0)] vs [(12.0, 1200.0, 2500.0)])
EH24-000104 | No exact match | Puitlaastplaat niiskuskindel P5 12x1200x2500mm | dimensions differ ([(18.0, 1200.0, 2600.0)] vs [(12.0, 1200.0, 2500.0)])
EH24-000105 | No exact match | Puitlaastplaat niiskuskindel P5 12x1200x2500mm | dimensions differ ([(22.0, 1200.0, 2600.0)] vs [(12.0, 1200.0, 2500.0)])
EH24-000106 | Not sold |  | no similar product in the store catalog
EH24-000107 | Not sold |  | no similar product in the store catalog
EH24-000108 | No exact match | Kipsplaat põranda VK 12,5x900x2000mm | brand is not Tycroc (Knauf); different model words (alusplaat, kaablile vs kipsplaat, vk); dimensions differ ([(20.0, 600.0, 1200.0)] vs [(12.5, 900.0, 2000.0)]); titles differ (similarity 49)
EH24-000109 | Not sold |  | no similar product in the store catalog
EH24-000110 | Not sold |  | no similar product in the store catalog
EH24-000111 | No exact match | Akustiline plaat P5 25x600x600mm natural | brand is not Tycroc (CEWOOD); model codes differ (uhp16c vs p5); titles differ (similarity 41)
EH24-000112 | No exact match | Kivivill PAROC SSB 1 30x600x1200mm | brand is not Tycroc (Paroc); model numbers differ ([18.0] vs [1.0]); titles differ (similarity 24)
EH24-000113 | Not sold |  | no similar product in the store catalog
EH24-000114 | No exact match | Kõnniteeplaat 60x600x600mm hall | brand is not Tycroc (Stoneroc); different model words (alusplaat, ilma, põrandakütte, sooneta vs hall, kõnniteeplaat); dimensions differ ([(30.0, 600.0, 600.0)] vs [(60.0, 600.0, 600.0)]); titles differ (similarity 33)
EH24-000115 | No exact match | Sokliplaat Tempsi Zoccolo Granito 8x600x1250mm 33R graniithall | different model words (hall, kivex vs granito, zoccolo); dimensions differ ([(11.0, 630.0, 1250.0)] vs [(8.0, 600.0, 1250.0)])
EH24-000116 | No exact match | Sokliplaat Tempsi Zoccolo Granito 8x600x1250mm 88R Verona-punane (Rosso) | different model words (graniit, kivex vs granito, rosso, verona, zoccolo); dimensions differ ([(11.0, 630.0, 1250.0)] vs [(8.0, 600.0, 1250.0)])
EH24-000118 | No exact match | Tsementkiudplaat Swisspearl Multiforce 9x1200x3000mm | different model words (tepepan vs multiforce, swisspearl); dimensions differ ([(8.0, 1250.0, 3000.0)] vs [(9.0, 1200.0, 3000.0)])
EH24-000120 | Needs review | Veekindel vineer I F/F akaatsia 15x1250x2500mm | 2 store listings fit at the same price; store codes differ
EH24-000121 | Needs review | Veekindel vineer I F/F akaatsia 18x1250x2500mm | 2 store listings fit at the same price; store codes differ
EH24-000142 | Needs review | Veekindel vineer II F/F kask 18x1500x3000mm | store title and attributes disagree on size ((18.0, 1500.0, 3000.0) vs (18.0, 1525.0, 3050.0))
EH24-000153 | No exact match | Niiskuskindel vineer WG/WG kask 21x1250x2500mm | dimensions differ ([(12.0, 750.0, 1000.0)] vs [(21.0, 1250.0, 2500.0)])
EH24-000154 | No exact match | Vineer C/C kask 18x1220x2440mm | dimensions differ ([(6.5, 750.0, 1000.0)] vs [(18.0, 1220.0, 2440.0)])
EH24-000155 | Needs review | Niiskuskindel vineer C/C kuusk 12x1250x2500mm WISA | reference brand unverified; different model words (iii vs niiskuskindel, wisa)
EH24-000156 | Needs review | Niiskuskindel vineer C/C kuusk 18x1250x2500mm WISA | reference brand unverified; different model words (iii vs niiskuskindel, wisa)
EH24-000157 | Needs review | Niiskuskindel vineer C/C kuusk 9x1250x2500mm WISA | reference brand unverified; different model words (iii vs niiskuskindel, wisa)
EH24-000158 | No exact match | Niiskuskindel vineer WG/WG kask 21x1250x2500mm | dimensions differ ([(4.0, 750.0, 1000.0)] vs [(21.0, 1250.0, 2500.0)])
EH24-000159 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000160 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000161 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000162 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000163 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000164 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000165 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000166 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000167 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000168 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000169 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000170 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000171 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000172 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000173 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000174 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000175 | No exact match | Välisvoodrilaud kuusk UTF 19x146x6000mm faasitud | brand is not Cedral (Puidukoda); different model words (classic, puidumustriga vs faasitud, kuusk, utf); dimensions differ ([(12.0, 186.0, 3600.0)] vs [(19.0, 146.0, 6000.0)])
EH24-000176 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000177 | No exact match | Sisevoodrilaud kuusk STV 12x95x3000mm | different model words (click, sile vs kuusk, stv); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(12.0, 95.0, 3000.0)])
EH24-000178 | No exact match | Sauna voodrilaud lepp STP 15x90x1500mm | different model words (click vs lepp, sauna, stp); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(15.0, 90.0, 1500.0)])
EH24-000179 | No exact match | Sauna voodrilaud lepp STP 15x90x1500mm | different model words (click vs lepp, sauna, stp); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(15.0, 90.0, 1500.0)])
EH24-000180 | No exact match | Sisevoodrilaud kuusk STV 12x95x3000mm | different model words (click, sile vs kuusk, stv); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(12.0, 95.0, 3000.0)])
EH24-000181 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000182 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000183 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000184 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000185 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000186 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000187 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000188 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000189 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000190 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000191 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000192 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000193 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000194 | No exact match | Välisvoodrilaud kuusk BLOCK 18x120x4200mm | brand is not Cedral (Puidukoda); different model words (click, puidumustriga vs block, kuusk); dimensions differ ([(10.0, 190.0, 3600.0)] vs [(18.0, 120.0, 4200.0)])
EH24-000196 | No exact match | Tsement SCHWENK Ultra Cement CEM I 20kg | different model words (ii vs cement, schwenk, ultra)
EH24-000197 | No exact match | Tsement SCHWENK Eco Cement CEM II 35kg | different model words (ll vs cement, eco, schwenk)
EH24-000198 | Needs review | Tsement SCHWENK Eco Cement CEM II 35kg | store title lacks: ll
EH24-000199 | Needs review | Tsement SCHWENK Super Cement CEM II 35kg | store title lacks: ll
EH24-000200 | No exact match | Tsement SCHWENK Ultra Cement CEM I 5kg | different model words (hall vs cement)
EH24-000201 | No exact match | Tsement AalborgWhite CEM I 5kg | different model words (uninaks vs aalborgwhite, cem)
EH24-000202 | Needs review | Tsement-lubikrohv PM Super 25kg | store title lacks: hall
EH24-000203 | No exact match | Tsement CEM I 52,5R valge 25kg | pack differs (5 kg vs [25.0])
EH24-000207 | No exact match | Armeerimissegu Weber Therm 310 25kg | brand is not Sakret (Weber); different model words (bak, kleepsegu vs therm)
EH24-000211 | No exact match | Bituumenmastiks webertec Superflex 10 30kg | different model words (aquastop vs superflex, webertec); pack differs (2.5 kg vs [30.0])
EH24-000212 | No exact match | Bituumenmastiks webertec Superflex 10 30kg | brand is not Icopal (Weber); different model words (eco, gumbit vs superflex, webertec); pack differs (20 kg vs [30.0])
EH24-000213 | No exact match | Mastiks Profizol Cold Glue 5kg | different model words (adhesive, ikopro vs glue)
EH24-000214 | No exact match | Bituumenmastiks webertec Superflex 10 30kg | different model words (all, ikopro, must, stick vs superflex, webertec)
EH24-000219 | No exact match | Dekoratiivne silikoonkrohv SIP/L 2mm 25kg teraline | different model words (muster, tera, valge vs teraline); mm sizes differ ([1.5] vs [2.0])
EH24-000223 | No exact match | Kipssegu Perlfix 30kg | different model words (kinnitussegu vs kipssegu); pack differs (12 kg vs [30.0])
EH24-000229 | Needs review | Tsementsegude külmumisvastane lisand AF 1L | store title adds: külmumisvastane, tsementsegude; titles only partly similar (58)
EH24-000230 | Needs review | Tsementsegude külmumisvastane lisand AF 5L | store title adds: külmumisvastane, tsementsegude; titles only partly similar (58)
EH24-000249 | No exact match | Plokiliim PL50 valge 25kg | brand is not Bauroc (Uninaks)
EH24-000250 | No exact match | Dekoratiivne silikoonkrohv SIP/B 1mm A-baas 25kg sile | brand is not Ceresit (Sakret); different model words (baas, silikaat vs abaas, dekoratiivne, sile, sip); mm sizes differ ([1.5] vs [1.0])
EH24-000251 | No exact match | Silikaatkrunt KS P 10L | different model words (ksp, värvitu vs ks)
EH24-000252 | No exact match | Dekoratiivne silikoonkrohv SIP/B 1mm A-baas 25kg sile | brand is not Ceresit (Sakret); different model words (ct vs abaas, dekoratiivne, sile, sip); mm sizes differ ([2.0] vs [1.0])
EH24-000253 | No exact match | Dekoratiivne silikoonkrohv SIP/B 1mm A-baas 25kg sile | different model words (valge vs abaas, dekoratiivne, sile)
EH24-000255 | No exact match | Armeerimissegu Aquapanel 25kg valge | different model words (armeersegu, liim, vahtplasti vs aquapanel, armeerimissegu, valge)
EH24-000256 | No exact match | Koldesegu 5kg | different model words (ahjusegu vs koldesegu); titles differ (similarity 48)
EH24-000257 | No exact match | Tasanduspahtel 5300 netfix fiberplaster 25kg | different model words (armeersegu vs tasanduspahtel)
EH24-000262 | No exact match | Betooni lisand Betotop 2 25kg | different model words (kuivsegu, zb vs betotop, lisand)
EH24-000267 | No exact match | Hüdroisolatsioon 4400 Multicoat 2kg | brand is not Sakret (Mira); different model words (bh vs multicoat); pack differs (25 kg vs [2.0])
EH24-000268 | No exact match | Jootebetoon Naks JC55 25kg | different model words (jootebeoon vs jootebetoon)
EH24-000269 | No exact match | Jootebetoon Naks JC55 25kg talvine | different model words (jootebeoon vs jootebetoon)
EH24-000275 | Needs review | Jootebetoon Naks JC70 25kg | brand not stated by store (expected Uninaks)
EH24-000280 | No exact match | Jootebetoon weber.vetonit 1000/3 25kg | different model words (jb vs vetonit); model numbers differ ([600.0] vs [3.0, 1000.0])
EH24-000286 | No exact match | Põrandasegu 360 EPS lightbeton 50l 18kg | different model words (kergbetoon vs põrandasegu)
EH24-000289 | Needs review | Betoon C30 25kg | store title lacks: kuivsegu; store title lacks model number [37.0]; titles only partly similar (70)
EH24-000291 | No exact match | Kiirkivinev elastne plaatimissegu FFKs 5kg | brand is not Ceresit (Sakret); different model words (kiirkivistuv, montaazisegu vs elastne, ffks, kiirkivinev, plaatimissegu)
EH24-000292 | Not sold |  | no similar product in the store catalog
EH24-000293 | No exact match | Aluskrunt Stuck-Primer 15kg | different model words (baugips, kips vs aluskrunt, primer, stuck); pack differs (25 kg vs [15.0]); titles differ (similarity 45)
EH24-000298 | No exact match | Kiirkivinev elastne plaatimissegu FFKs 25kg | brand is not Ceresit (Sakret); different model words (kiirkivistuv, montaazisegu vs elastne, ffks, kiirkivinev, plaatimissegu); pack differs (2 kg vs [25.0])
EH24-000299 | No exact match | Kiirkivinev elastne plaatimissegu FFKs 5kg | brand is not Ceresit (Sakret); different model words (kiirkivistuv, montaazisegu vs elastne, ffks, kiirkivinev, plaatimissegu)
EH24-000308 | No exact match | Põrandasegu isetasanduv Weberfloor 110 20kg | different model words (outdoor, parandus, repair, tasandusbetoon vs isetasanduv, põrandasegu, weberfloor); pack differs (5 kg vs [20.0]); titles differ (similarity 48)
EH24-000309 | No exact match | Parandussegu bauroc 20kg talvine | store product is a winter grade; reference is not
EH24-000310 | No exact match | Parandussegu bauroc 20kg talvine | brand is not Sakret (Bauroc); store product is a winter grade; reference is not; pack differs (10 kg vs [20.0])
EH24-000315 | No exact match | Kiirkivinev remontsegu RS 10kg | different model words (kiirkivistuv, outdoor, remontbetoonsegu, repair, weber vs kiirkivinev, remontsegu, rs); pack differs (15 kg vs [10.0])
EH24-000317 | No exact match | Kuivbetoon BE 1000kg | brand is not Weber (Sakret); pack differs (25 kg vs [1000.0])
EH24-000319 | Needs review | Tavabetoon Weber S-30 25kg | store title lacks: kuivsegu
EH24-000320 | No exact match | Betoon C40 25kg talvine | different model words (tsementsegu vs betoon)
EH24-000321 | No exact match | Tulekindel valusegu VM Tuli 25kg | different model words (valumass vs tuli, valusegu, vm); pack differs (20 kg vs [25.0])
EH24-000335 | No exact match | Soojustusplaat EPS 120-100 Perimeeter (5tk/6m2) | brand is not ESTplast (Reideni plaat); different model words (pluss, vahtplast vs soojustusplaat)
EH24-000336 | No exact match | Soojustusplaat EPS 120-150 Perimeeter (3tk/3,6m2) | brand is not ESTplast (Reideni plaat); different model words (pluss, vahtplast vs soojustusplaat)
EH24-000337 | No exact match | Soojustusplaat EPS 120 Perimeeter Pluss 50/100/150mm | different model words (vahtplast vs soojustusplaat); model numbers differ ([120.0] vs [100.0, 120.0])
EH24-000338 | No exact match | Metallplaat 2,0x100x200mm ava 11mm | different model words (vahtplast vs ava, metallplaat); dimensions differ ([(1200.0, 1000.0, 25.0)] vs [(2.0, 100.0, 200.0)]); titles differ (similarity 50)
EH24-000339 | No exact match | Soojustusplaat EPS 120 Perimeeter Pluss 50/100/150mm | different model words (vahtplast vs eps, soojustusplaat); model codes differ (eps120 vs 50/100/150mm)
EH24-000340 | No exact match | Soojustusplaat EPS 60-100 Fassaad (10tk/6m2) | brand is not ESTplast (Reideni plaat); different model words (vahtplast vs soojustusplaat); pack differs (7.2 m² vs [6.0])
EH24-000341 | No exact match | Soojustusplaat EPS 60-50 Fassaad (20tk/12m2) | brand is not ESTplast (Reideni plaat); different model words (pk, vahtplast vs soojustusplaat)
EH24-000342 | No exact match | Soojustusplaat EPS 60-200 Fassaad (4tk/2,4m2) | brand is not ESTplast (Reideni plaat); different model words (vahtplast vs soojustusplaat); pack differs (14.4 m² vs [2.4])
EH24-000343 | No exact match | Katuseplaat PAROC ROS 60 40x1200x1800mm 64,8m2 | brand is not ESTplast (Paroc); different model words (eps, fassaad, vahtplast vs katuseplaat, ros); dimensions differ ([(600.0, 1000.0, 150.0)] vs [(40.0, 1200.0, 1800.0)]); pack differs (4.8 m² vs [64.8]); titles differ (similarity 48)
EH24-000344 | No exact match | Soojustusplaat EPS 80-50 (10tk/12m2) | brand is not ESTplast (Reideni plaat); different model words (põrand, vahtplast vs soojustusplaat); titles differ (similarity 51)
EH24-000345 | Not sold |  | no similar product in the store catalog
EH24-000346 | No exact match | Kipsplaat MINI GKB/A 12,5x900x1300mm | dimensions differ ([(12.5, 1200.0, 2600.0)] vs [(12.5, 900.0, 1300.0)])
EH24-000347 | Needs review | Karkassipost CW 95/40/0,6mm 3000mm (8tk) | reference brand unverified; store title adds: cw; store title mentions 8 pcs per pack/pallet; store title lacks model number [35.0]; store title lacks model code r66
EH24-000379 | Needs review | Kipsplaat Akustik 8/12/50R 12x1200x2000mm must | store title and attributes disagree on size ((12.0, 1200.0, 2000.0) vs (12.5, 1200.0, 2000.0))
EH24-000385 | Needs review | Kipsplaat Akustik 8x18Q 12,5x1188x1998mm must | 3 store products fit; prices differ
EH24-000389 | No exact match | Kipsplaat standard GKB 12,5x1200x2800mm | brand is not Gyproc (Norgips)
EH24-000393 | Needs review | Kipsplaat Gyproc Habito 12,5x1200x2700mm | store title and attributes disagree on size ((12.5, 1200.0, 2700.0) vs (12.5, 1200.0, 3600.0))
EH24-000435 | No exact match | Soojustusplaat FF-PIR ALK 30x600x2400mm sulundiga | different model words (ffpir vs ff, pir, soojustusplaat, sulundiga); dimensions differ ([(600.0, 2400.0)] vs [(30.0, 600.0, 2400.0)]); titles differ (similarity 50)
EH24-000436 | No exact match | Soojustusplaat FF-PIR ALK 30x600x1200mm sulundiga | different model words (ffpir, sauna vs alk, ff, pir, soojustusplaat, sulundiga); dimensions differ ([(600.0, 1200.0)] vs [(30.0, 600.0, 1200.0)]); titles differ (similarity 48)
EH24-000437 | Needs review | Soojustusplaat FF-PIR ALK 100x600x2400mm sulundiga | brand not stated by store (expected Finnfoam); different model words (isolatsiooniplaat vs soojustusplaat, sulundiga); store sells per pack, reference per piece; titles only partly similar (63)
EH24-000438 | Needs review | Soojustusplaat FF-PIR ALK 50x600x2400mm sulundiga | brand not stated by store (expected Finnfoam); different model words (isolatsiooniplaat vs soojustusplaat, sulundiga); store sells per pack, reference per piece; titles only partly similar (63)
EH24-000439 | No exact match | Isolatsioon Jackofoam® XPS 300 100x585x1185mm, 2,77m2 | brand is not Finnfoam (Isover)
EH24-000440 | No exact match | Isolatsioon Jackofoam® XPS 300 50x585x1185mm, 5,55m2 | brand is not Finnfoam (Isover)
EH24-000441 | No exact match | Soojustusplaat FF-PIR GYL 40 40x600x2600mm sulundiga | different model words (ffpir, kipspinnaga vs ff, pir, sulundiga); dimensions differ ([(600.0, 2600.0)] vs [(40.0, 600.0, 2600.0)])
EH24-000445 | No exact match | Klaasvill Isover RKL Facade 30x1200x3000mm 25,20m2 | different model words (teip vs rkl)
EH24-000446 | Needs review | Klaasvill Isover TK 90 20x90x14000mm (140jm) | store title lacks: facade, teip; store sells per pack, reference per linear m; titles only partly similar (62)
EH24-000449 | No exact match | Klaasvill Isover Premium 33 50x560x870mm (7,8m2) | pack differs (7.79 m² vs [7.8])
EH24-000459 | No exact match | Soojustusplaat Jackodur EVO 300 GE GL 20x600x1250mm | different model words (fi vs evo, ge, gl, jackodur); dimensions differ ([(20.0, 600.0, 2500.0)] vs [(20.0, 600.0, 1250.0)])
EH24-000460 | Needs review | Soojustusplaat XPS FL-300 100x585x2485mm poolsulundiga, 4,36m2 | brand not stated by store (expected Finnfoam); store title adds: fl, poolsulundiga, xps; store sells per pack, reference per piece
EH24-000461 | Needs review | Soojustusplaat XPS FL-300 50x585x2485mm poolsulundiga, 7,27m2 | brand not stated by store (expected Finnfoam); store title adds: fl, poolsulundiga, xps; store sells per pack, reference per piece
EH24-000462 | No exact match | Soojustusplaat FF-PIR ALK 100x600x2400mm sulundiga | different model words (soone, tapiga, universal vs alk, ff, sulundiga); dimensions differ ([(100.0, 1200.0, 2400.0)] vs [(100.0, 600.0, 2400.0)])
EH24-000463 | No exact match | Soojustusplaat FF-PIR ALK 150x600x2400mm sulundiga | different model words (soone, tapiga, universal vs alk, ff, sulundiga); dimensions differ ([(150.0, 1200.0, 2400.0)] vs [(150.0, 600.0, 2400.0)])
EH24-000464 | No exact match | Soojustusplaat FF-PIR ALK 50x600x2400mm sulundiga | different model words (soone, tapiga, universal vs alk, ff, sulundiga); dimensions differ ([(50.0, 1200.0, 2400.0)] vs [(50.0, 600.0, 2400.0)])
EH24-000465 | No exact match | Veekindel hüdroisolatsioonikangas DIE 1x15m | brand is not Tycroc (Sakret); different model words (ehitus, isolatsioonplaat, twp vs die, hüdroisolatsioonikangas); dimensions differ ([(2500.0, 1200.0, 12.0)] vs [(1000.0, 15000.0)])
EH24-000467 | No exact match | Peenbetoon Weber S-06 25kg | different model words (peentasandussegu vs peenbetoon)
EH24-000473 | No exact match | Põrandasegu Põrandanaks 25kg | pack differs (5 kg vs [25.0])
EH24-000478 | Needs review | Põrandasegu weberfloor 200 RAPID 20kg | store title lacks: kiirkivistuv
EH24-000481 | No exact match | Põrandatasandussegu FS 25kg | brand is not Weber Saint-Gobain (Sakret); different model words (kiirkivistuv, quickrep, weber vs fs); pack differs (5 kg vs [25.0])
EH24-000482 | No exact match | Plaatimissegu Weber Rex Fix 20kg | different model words (floor, põrandavalamissegu vs fix, plaatimissegu, rex)
EH24-000483 | No exact match | Viimistluspahtel Weber LR+ 20kg | different model words (floor, põrandaviimistlussegu vs lr, plus, viimistluspahtel)
EH24-000484 | Needs review | Põrandasegu isetasanduv tasandussegu Mira 6700 Cemplan 25kg | store title adds: isetasanduv, põrandasegu
EH24-000485 | Needs review | Tasandussegu TT 20kg | store title lacks: hall
EH24-000486 | No exact match | Sillus 100x185x1490mm | dimensions differ ([(100.0, 1490.0)] vs [(100.0, 185.0, 1490.0)])
EH24-000487 | No exact match | Sillus 100x185x1790mm | dimensions differ ([(100.0, 1790.0)] vs [(100.0, 185.0, 1790.0)])
EH24-000488 | No exact match | Sillus 150x185x1790mm | dimensions differ ([(150.0, 1190.0)] vs [(150.0, 185.0, 1790.0)])
EH24-000489 | No exact match | Sillus 150x185x1490mm | dimensions differ ([(150.0, 1490.0)] vs [(150.0, 185.0, 1490.0)])
EH24-000490 | No exact match | Sillus 150x185x1790mm | dimensions differ ([(150.0, 1790.0)] vs [(150.0, 185.0, 1790.0)])
EH24-000491 | No exact match | Sillus 150x185x2090mm | dimensions differ ([(150.0, 2090.0)] vs [(150.0, 185.0, 2090.0)])
EH24-000492 | No exact match | Sillus 150x185x2390mm | dimensions differ ([(150.0, 2390.0)] vs [(150.0, 185.0, 2390.0)])
EH24-000493 | No exact match | Sillus 200x185x1790mm | dimensions differ ([(200.0, 1190.0)] vs [(200.0, 185.0, 1790.0)])
EH24-000494 | No exact match | Sillus 200x185x1790mm | dimensions differ ([(200.0, 1790.0)] vs [(200.0, 185.0, 1790.0)])
EH24-000495 | No exact match | Sillus 200x185x2090mm | dimensions differ ([(200.0, 2090.0)] vs [(200.0, 185.0, 2090.0)])
EH24-000496 | No exact match | Sillus 200x185x2390mm | dimensions differ ([(200.0, 2390.0)] vs [(200.0, 185.0, 2390.0)])
EH24-000497 | No exact match | Sillus 200x185x2690mm | dimensions differ ([(200.0, 2690.0)] vs [(200.0, 185.0, 2690.0)])
EH24-000498 | No exact match | Sillus 200x185x2990mm | dimensions differ ([(200.0, 2990.0)] vs [(200.0, 185.0, 2990.0)])
EH24-000499 | No exact match | Sillus 250x185x1790mm | dimensions differ ([(250.0, 1190.0)] vs [(250.0, 185.0, 1790.0)])
EH24-000500 | No exact match | Sillus 250x185x1490mm | dimensions differ ([(250.0, 1490.0)] vs [(250.0, 185.0, 1490.0)])
EH24-000501 | No exact match | Sillus 250x185x1790mm | dimensions differ ([(250.0, 1790.0)] vs [(250.0, 185.0, 1790.0)])
EH24-000502 | No exact match | Sillus 250x185x2090mm | dimensions differ ([(250.0, 2090.0)] vs [(250.0, 185.0, 2090.0)])
EH24-000503 | No exact match | Sillus 250x185x2390mm | dimensions differ ([(250.0, 2390.0)] vs [(250.0, 185.0, 2390.0)])
EH24-000504 | No exact match | Sillus 250x185x2690mm | dimensions differ ([(250.0, 2690.0)] vs [(250.0, 185.0, 2690.0)])
EH24-000505 | Needs review | Sillus 375x200x3000mm | 4 store products fit; prices differ
EH24-000506 | No exact match | Sillus 100x185x1790mm | dimensions differ ([(100.0, 1190.0)] vs [(100.0, 185.0, 1790.0)])
EH24-000507 | Not sold |  | no similar product in the store catalog
EH24-000511 | No exact match | Kivivill Superrock Premium 75x610x1000mm (6,1m2) | dimensions differ ([(150.0, 1000.0, 610.0)] vs [(75.0, 610.0, 1000.0)]); pack differs (3.05 m² vs [6.1])
EH24-000513 | No exact match | Kivivill PAROC FPB 10 10x600x1200mm (3,60m2) | pack differs (0.72 m² vs [3.6])
EH24-000514 | No exact match | Kivivill PAROC FPS 14 50x600x1200mm (2,88m2) | pack differs (0.72 m² vs [2.88])
EH24-000515 | No exact match | Kivivill Frontrock Plus 100x600x1000mm (1,8m2) | dimensions differ ([(1200.0, 200.0, 50.0)] vs [(100.0, 600.0, 1000.0)]); pack differs (1.92 m² vs [1.8])
EH24-000517 | No exact match | Kivivill PAROC Linio 15 30x600x1200mm (5,04m2) | dimensions differ ([(600.0, 1200.0)] vs [(30.0, 600.0, 1200.0)])
EH24-000518 | No exact match | Kivivill PAROC SSB 1 20x600x1200mm | different model words (alu, fireplace vs ssb); dimensions differ ([(600.0, 1000.0, 30.0)] vs [(20.0, 600.0, 1200.0)])
EH24-000522 | Needs review | Kivivill PAROC Linio 10 200x600x1200mm (1,44m2) | reference pack unspecified
EH24-000523 | Needs review | Kivivill PAROC Linio 10 50x600x1200mm (4,32m2) | reference pack unspecified
EH24-000524 | No exact match | Kivivill PAROC Ultra 100x565x1220mm (5,51m2) | dimensions differ ([(100.0, 565.0, 1200.0)] vs [(100.0, 565.0, 1220.0)])
EH24-000525 | No exact match | Kivivill PAROC Ultra 100x610x1220mm (5,95m2) | dimensions differ ([(100.0, 610.0, 1200.0)] vs [(100.0, 610.0, 1220.0)])
EH24-000546 | No exact match | Kivivill Frontrock Plus 100x600x1000mm (1,8m2) | different model words (firerock vs frontrock, plus); dimensions differ ([(1000.0, 600.0, 25.0)] vs [(100.0, 600.0, 1000.0)]); pack differs (4.8 m² vs [1.8])
EH24-000547 | No exact match | Kivivill Frontrock Plus 50x600x1000mm (3,6m2) | pack differs (1 m² vs [3.6])
EH24-000548 | No exact match | Kivivill Rockwool Frontrock Super 200x600x1000mm (1,2m2) | different model words (granrock, puistevill vs frontrock)
EH24-000549 | No exact match | Kivivill Frontrock Plus 100x600x1000mm (1,8m2) | different model words (prorox, sl vs frontrock, plus); dimensions differ ([(1000.0, 600.0, 50.0)] vs [(100.0, 600.0, 1000.0)]); pack differs (4.8 m² vs [1.8])
EH24-000550 | No exact match | Kivivill Rockwool Toprock Plus 100x1000x4000mm (4m2) | different model words (prorox, wm vs plus, toprock); dimensions differ ([(4000.0, 1000.0, 50.0)] vs [(100.0, 1000.0, 4000.0)])
EH24-000551 | No exact match | Kivivill Rockwool Toprock Plus 100x1000x4000mm (4m2) | different model words (fooliumiga, prorox, wm vs plus, toprock); dimensions differ ([(4000.0, 1000.0, 50.0)] vs [(100.0, 1000.0, 4000.0)])
EH24-000552 | Needs review | Kivivill Acoustic Rockmin Plus 66x610x1000mm (7,32m2) | store title adds: acoustic
EH24-000556 | Needs review | Kivivill Rockwool Toprock Plus 150x1000x3000mm (3m2) | store title lacks: rull
EH24-000557 | Needs review | Kivivill Rockwool Toprock Plus 100x1000x4000mm (4m2) | store title lacks: rull
EH24-000558 | Needs review | Kivivill PAROC FPB 10 10x600x1200mm (3,60m2) | different model words (tuletõkkeplaat vs fpb); store sells per pack, reference per piece; store title lacks model code fpb10; titles only partly similar (64)
EH24-000559 | Needs review | Kivivill PAROC SSB 1 20x600x1200mm | different model words (tuletõkkeplaat vs ssb); store sells per pack, reference per piece; store title lacks model code fps14
EH24-000560 | Needs review | Kivivill PAROC SSB 1 30x600x1200mm | different model words (tuletõkkeplaat vs ssb); store sells per pack, reference per piece; store title lacks model code fps14
EH24-000561 | Needs review | Kivivill PAROC SSB 1 50x600x1200mm | different model words (tuletõkkeplaat vs ssb); store sells per pack, reference per piece; store title lacks model code fps14
EH24-000562 | No exact match | Tuuletõkkeplaat 25x1200x2700mm | dimensions differ ([(2000.0, 1200.0, 20.0)] vs [(25.0, 1200.0, 2700.0)])
EH24-000564 | Needs review | Klaasvill Isover Acoustic 50x610x1310mm (15,98m2) | store title lacks: pk
EH24-000566 | Needs review | Klaasvill Isover Acoustic 66x610x1310mm (12,78m2) | store title lacks: pk
EH24-000567 | Needs review | Klaasvill Isover Acoustic 95x610x1310mm (7,99m2) | store title lacks: pk
EH24-000568 | No exact match | Klaasvill Isover RKL Facade 50x1200x3000mm 14,4m2 | different model words (climcover, cr vs facade, rkl); dimensions differ ([(1200.0, 7000.0, 50.0)] vs [(50.0, 1200.0, 3000.0)]); pack differs (8.4 m² vs [14.4])
EH24-000574 | Needs review | Klaasvill Isover SK-C 20x140x14000mm (112jm) | store sells per pack, reference per linear m
EH24-000575 | Needs review | Klaasvill Isover SK-C 20x200x14000mm (70jm) | store sells per pack, reference per linear m
EH24-000576 | Needs review | Klaasvill Isover SK-C 20x90x14000mm (140jm) | store sells per pack, reference per linear m
EH24-000577 | No exact match | Klaasvill Isover Standard Roll 40 50x1220x7000mm (17,08m2) | dimensions differ ([(100.0, 1220.0, 7000.0)] vs [(50.0, 1220.0, 7000.0)]); pack differs (8.54 m² vs [17.08])
EH24-000578 | Needs review | Klaasvill Isover Standard Roll 40 50x1220x7000mm (17,08m2) | store title lacks: rull, twin
EH24-000579 | No exact match | Klaasvill Isover RKL-31 50x1200x3000mm 14,4m2 | different model words (vkl vs rkl); dimensions differ ([(1200.0, 2700.0, 13.0)] vs [(50.0, 1200.0, 3000.0)]); pack differs (32.4 m² vs [14.4])
EH24-000580 | No exact match | Klaasvill Isover RKL-31 50x1200x1800mm 8,64m2 | brand is not Knauf Insulation (Isover); different model words (ekoboard, knauf vs rkl); dimensions differ ([(66.0, 1250.0, 610.0)] vs [(50.0, 1200.0, 1800.0)]); pack differs (10.68 m² vs [8.64])
EH24-000581 | Not sold |  | no similar product in the store catalog
EH24-000582 | No exact match | Klaasvill Acoustic Flo 20x600x1200mm (10,08m2) | different model words (pk, ultra vs flo); dimensions differ ([(100.0, 610.0, 1250.0)] vs [(20.0, 600.0, 1200.0)]); pack differs (6.1 m² vs [10.08])
EH24-000583 | No exact match | Klaasvill Acoustic Flo 20x600x1200mm (10,08m2) | different model words (pk, ultra vs flo); dimensions differ ([(50.0, 610.0, 1250.0)] vs [(20.0, 600.0, 1200.0)]); pack differs (12.2 m² vs [10.08])
EH24-000584 | No exact match | Klaasvill Acoustic Flo 20x600x1200mm (10,08m2) | different model words (pk, ultra vs flo); dimensions differ ([(66.0, 610.0, 1250.0)] vs [(20.0, 600.0, 1200.0)]); pack differs (9.15 m² vs [10.08])
EH24-000585 | No exact match | Tuuletõkkeplaat 25x1200x3000mm | brand is not Isover (Isoplaat); dimensions differ ([(1800.0, 1200.0, 30.0)] vs [(25.0, 1200.0, 3000.0)])
EH24-000590 | No exact match | Müürisegu M100 valge 25kg | brand is not Sakret (Uninaks); model codes differ (kzm2 vs m100)
EH24-000593 | Needs review | Müüri- ja krohvisegu ZM 1000kg | 2 store products fit; prices differ
EH24-000601 | Needs review | Müüri- ja krohvisegu ZM 25kg | store title adds: krohvisegu; titles only partly similar (64)
EH24-000602 | No exact match | Müürisegu Weber M100/600 25kg talvine | store product is a winter grade; reference is not; pack differs (5 kg vs [25.0])
EH24-000606 | Needs review | Plokiliim PL50 valge 25kg | reference brand unverified; store title lacks: gms
EH24-000607 | No exact match | Koldesegu 5kg | pack differs (25 kg vs [5.0]); titles differ (similarity 54)
EH24-000609 | No exact match | Tasanduskrohv GP 25kg | different model words (ak, antiikkrohv vs gp, tasanduskrohv); pack differs (20 kg vs [25.0])
EH24-000616 | No exact match | Käsikrohv Rotband 30kg | different model words (kipskrohv vs käsikrohv); pack differs (10 kg vs [30.0])
EH24-000619 | Needs review | Pumbatav lubitsement-kergkrohv MAP-MFF 30kg | store title adds: lubitsement, pumbatav
EH24-000621 | Needs review | Universaalne krohvisegu Naks KS 25kg hall | store title adds: hall, ks, naks, universaalne; store sells per bag, reference per piece; store title lacks model number [4.0]
EH24-000634 | No exact match | Krohvisegu hall 1000kg | pack differs (7.5 kg vs [1000.0])
EH24-000642 | No exact match | Bituumenharjaplaat 450x850mm must | different model words (aqualine, bituumenlaineplaat, star vs bituumenharjaplaat); dimensions differ ([(2000.0, 930.0)] vs [(450.0, 850.0)])
EH24-000643 | No exact match | Bituumenharjaplaat 450x850mm pruun | different model words (aqualine, bituumenlaineplaat, star vs bituumenharjaplaat); dimensions differ ([(2000.0, 930.0)] vs [(450.0, 850.0)])
EH24-000648 | Needs review | Bituumenrullmaterjal Mida Light G 1x10m | reference pack unspecified
EH24-000657 | No exact match | Bituumensindel Duration Terra Cotta (3,05m2) | different model words (icopal, looduspruun, pk, plano, tema vs cotta, duration, terra); pack differs (3 m² vs [3.05])
EH24-000662 | Needs review | Bituumensindli stardiriba 0,34x2m | store title and attributes disagree on size ((340.0, 2000.0) vs (10.0, 340.0, 1000.0))
EH24-000663 | No exact match | Eterniit Gotika 585x920mm hall | different model words (agro vs gotika); dimensions differ ([(1130.0, 1750.0)] vs [(585.0, 920.0)])
EH24-000664 | No exact match | Eterniit Agro XL 1130x2500mm pruun | dimensions differ ([(1130.0, 1750.0)] vs [(1130.0, 2500.0)])
EH24-000666 | No exact match | Eterniit Villa 875x920mm grafiit | different model words (asbestivaba, renaissance vs villa); dimensions differ ([(1000.0, 1130.0)] vs [(875.0, 920.0)])
EH24-000667 | No exact match | Eterniit Agro XL 1130x2500mm pruun | different model words (asbestivaba, renaissance vs agro, xl); dimensions differ ([(1000.0, 1130.0)] vs [(1130.0, 2500.0)])
EH24-000668 | No exact match | Eterniit Klasika 1130x1250mm hall, värvimata | different model words (asbestivaba, renaissance vs hall, klasika); dimensions differ ([(1000.0, 1130.0)] vs [(1130.0, 1250.0)])
EH24-000669 | Needs review | Eterniit Gotika 585x920mm antratsiit | store title and attributes disagree on size ((585.0, 920.0) vs (57.0, 875.0, 920.0))
EH24-000670 | Needs review | Eterniit Gotika 585x920mm hall | store title and attributes disagree on size ((585.0, 920.0) vs (57.0, 585.0, 920.0))
EH24-000671 | Needs review | Eterniit Gotika 585x920mm must | store title and attributes disagree on size ((585.0, 920.0) vs (57.0, 585.0, 920.0))
EH24-000672 | Needs review | Eterniit Gotika 585x920mm tumepunane | store title and attributes disagree on size ((585.0, 920.0) vs (57.0, 585.0, 920.0))
EH24-000673 | Needs review | Eterniit Klasika 1130x1250mm antratsiit | store title and attributes disagree on size ((1130.0, 1250.0) vs (46.0, 1130.0, 1250.0))
EH24-000674 | Needs review | Eterniit Klasika 1130x1250mm grafiit | store title and attributes disagree on size ((1130.0, 1250.0) vs (30.0, 1250.0, 1130.0))
EH24-000675 | Needs review | Eterniit Klasika 1130x1250mm hall, värvimata | store title and attributes disagree on size ((1130.0, 1250.0) vs (30.0, 1250.0, 1130.0))
EH24-000676 | Needs review | Eterniit Klasika 1130x1250mm kirsipunane | store title and attributes disagree on size ((1130.0, 1250.0) vs (30.0, 1250.0, 1130.0))
EH24-000677 | Needs review | Eterniit Klasika 1130x1250mm pruun | store title and attributes disagree on size ((1130.0, 1250.0) vs (30.0, 1250.0, 1130.0))
EH24-000678 | Needs review | Eterniit Klasika 1130x1250mm tellisepunane | store title and attributes disagree on size ((1130.0, 1250.0) vs (46.0, 1130.0, 1250.0))
EH24-000679 | Needs review | Eterniit Klasika 1130x1250mm tumepunane | store title and attributes disagree on size ((1130.0, 1250.0) vs (30.0, 1250.0, 1130.0))
EH24-000680 | Needs review | Eterniit Villa 875x920mm antratsiit | store title and attributes disagree on size ((875.0, 920.0) vs (57.0, 875.0, 920.0))
EH24-000681 | Needs review | Eterniit Villa 875x920mm grafiit | store title and attributes disagree on size ((875.0, 920.0) vs (57.0, 875.0, 920.0))
EH24-000682 | Needs review | Eterniit Villa 875x920mm kirsipunane | store title and attributes disagree on size ((875.0, 920.0) vs (57.0, 875.0, 920.0))
EH24-000684 | Needs review | Eterniit Villa 875x920mm must | brand not stated by store (expected Eternit); different model words (pruun vs must)
EH24-000685 | Needs review | Eterniit Villa 875x920mm roheline | store title and attributes disagree on size ((875.0, 920.0) vs (57.0, 875.0, 920.0))
EH24-000686 | Needs review | Eterniit Villa 875x920mm tellisepunane | store title and attributes disagree on size ((875.0, 920.0) vs (57.0, 875.0, 920.0))
EH24-000687 | Needs review | Eterniit Villa 875x920mm must | brand not stated by store (expected Eternit); different model words (tsementhall vs must)
EH24-000707 | Not sold |  | no similar product in the store catalog
EH24-000708 | Not sold |  | no similar product in the store catalog
EH24-000709 | Not sold |  | no similar product in the store catalog
EH24-000710 | Not sold |  | no similar product in the store catalog
EH24-000711 | No exact match | Bituumendsindel Eco Roof Hexagonal (2,3m2) hall | brand is not Mida (Tegola); different model words (kärgkate, yoga vs bituumendsindel, eco, roof); pack differs (2 m² vs [2.3])
EH24-000712 | No exact match | Pealiskate SBS katusekate Midafleks EKP 5.0 1x10m | different model words (baltbit, lamekatuse vs ekp, katusekate, midafleks); dimensions differ ([(1000.0, 7500.0)] vs [(1000.0, 10000.0)])
EH24-000713 | Not sold |  | no similar product in the store catalog
EH24-000714 | Needs review | Ruberoid pealis- ja aluskate P-300 1x15m | reference pack unspecified
EH24-000719 | Needs review | Aluskate Delta-Vent N 1,5x50m | reference pack unspecified
EH24-000720 | Needs review | Aluskate Delta-Vent N+ 1,5x50m | reference pack unspecified
EH24-000725 | Needs review | Aluskate Leku Vent T+ 1,5x50m | reference pack unspecified
EH24-000728 | Needs review | Aluskate Puumarket Classic 150g 1,5x50m (75m2) | store title and attributes disagree on size ((1500.0, 50000.0) vs (30.0, 30.0, 1500.0))
EH24-000729 | Needs review | Aluskate Red Strong 180g 1,5x50m | store title and attributes disagree on size ((1500.0, 50000.0) vs (250.0, 1500.0, 50000.0))
EH24-000733 | Needs review | Aluskate Roofproof 1,5x40m 140g | reference pack unspecified
EH24-000734 | Needs review | Aluskate SOLITEX MENTO 1000 1,5x50m | reference pack unspecified
EH24-000735 | Needs review | Aluskate SOLITEX MENTO 1000 3x50m | reference pack unspecified
EH24-000736 | Needs review | Aluskate SOLITEX MENTO 3000 1,5x50m | reference pack unspecified
EH24-000737 | Needs review | Aluskate SOLITEX MENTO PLUS 1,5x50m | reference pack unspecified
EH24-000738 | Needs review | Aluskate Rewasi 120g 1,5x50m (75m²) | reference brand unverified; store title lacks: rullis, tuuletõke; store title lacks model number [170.0]; store title lacks model code sk2
EH24-000739 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (hd, housewrap, kihiline, pe, sein vs solid); reference pack unspecified; store title lacks model number [1.0]; titles only partly similar (57)
EH24-000740 | Needs review | Aluskate Tyvek Pro 2508B 3x50m | different model words (hd, housewrap, kihiline, pe, sein vs pro); reference pack unspecified; store title lacks model number [1.0]; titles only partly similar (62)
EH24-000741 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (hd, katus, kihiline, pe, sein, soft vs solid); reference pack unspecified; store title lacks model number [1.0]; titles only partly similar (57)
EH24-000742 | Needs review | Aluskate Tyvek Pro 2460B 3x100m | different model words (hd, katus, kihiline, pe, sein, soft vs pro); reference pack unspecified; store title lacks model number [1.0]
EH24-000743 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | store title lacks: hd, katus, kihiline, pe, sein; reference pack unspecified; store title lacks model number [1.0]
EH24-000744 | Needs review | Aluskate Tyvek Solid 2480B 3,0x100m | store title lacks: hd, katus, kihiline, pe, sein; reference pack unspecified; store title lacks model number [1.0]
EH24-000745 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (hd, kat, kih, maxprotect, pe, pp, sein vs solid); reference pack unspecified; store title lacks model number [2.0]; titles only partly similar (57)
EH24-000746 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (hd, kat, kih, pe, plus, pp, sein, supro, teip vs solid); reference pack unspecified; store title lacks model number [2.0]; titles only partly similar (57)
EH24-000747 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (hd, katus, kihi, pe, plus, pp, pro, sein, teip vs solid); reference pack unspecified; store title lacks model number [2.0]; titles only partly similar (57)
EH24-000748 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (hd, katus, kihiline, pe, pp, pro, sein vs solid); reference pack unspecified; store title lacks model number [2.0]; titles only partly similar (57)
EH24-000749 | Needs review | Aluskate Tyvek Pro 2508B 3x50m | store title lacks: hd, katus, kihiline, pe, pp, sein; reference pack unspecified; store title lacks model number [2.0]
EH24-000750 | Needs review | Aluskate Tyvek UV Facade 2524B 1,5x50m | store title lacks: fasaadile, hd, hingav, pe, pp; reference pack unspecified
EH24-000751 | Needs review | Aluskate Tyvek Pro 2508B 3x50m | different model words (facade, fasaadile, hd, hingav, pe, pp, uv vs pro); reference pack unspecified; titles only partly similar (62)
EH24-000752 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (firecurb, housewrap, kih, mittesütt vs solid); reference pack unspecified; store title lacks model number [1.0]; titles only partly similar (57)
EH24-000753 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | different model words (firecurb, kiht, mittesüttiv, soft vs solid); reference pack unspecified; store title lacks model number [1.0]; titles only partly similar (57)
EH24-000754 | Needs review | Aluskate Tyvek Solid 2480B 1,5x50m | reference pack unspecified
EH24-000755 | Needs review | Aluskate Tyvek Solid 2480B 2,8x100m | reference pack unspecified
EH24-000756 | Needs review | Aluskate Tyvek Solid 2480B 3,0x100m | reference pack unspecified
EH24-000757 | No exact match | Aluskate SOLITEX MENTO 1000 1,5x50m | brand is not SIGA (Pro Clima); model numbers differ ([150.0] vs [1000.0]); titles differ (similarity 52)
EH24-000758 | Needs review | Difuusne õhutõkke- ja ilmastikukaitsekangas SOLITEX Adero 3000 1,5x50m | reference pack unspecified
EH24-000759 | Needs review | Ilmastikukaitsekangas SOLITEX Adero 1000 1,5x30m isekleepuv | reference pack unspecified
EH24-000760 | Needs review | Iseliimuv aluskate Startbar SA 1x10m | store title and attributes disagree on size ((1000.0, 10000.0) vs (1000.0, 300.0, 300.0))
EH24-000761 | No exact match | Aluskate Anticon Diffo 1,5x40m (60m2) | different model words (katuse vs diffo); pack differs (75 m² vs [60.0])
EH24-000762 | No exact match | Aluskate Red Strong 180g 1,5x50m | different model words (decora, katuse vs red)
EH24-000763 | No exact match | Aluskate A-kate PE 1,5x40m (60m2) | different model words (antikon, elkatek, katuse vs akate, pe)
EH24-000764 | Not sold |  | no similar product in the store catalog
EH24-000765 | No exact match | Tuuletõkkekangas Leku-Vent 3x50m 100g/m2, hingav | different model words (aluskate, fortex, katuse, max, teibiga vs leku, tuuletõkkekangas, vent); titles differ (similarity 53)
EH24-000766 | No exact match | Aluskate A-kate PE 1,5x40m (60m2) | different model words (fortex, hingav, katuse, profi vs akate, pe); pack differs (75 m² vs [60.0])
EH24-000767 | Needs review | Aluskate Isocon 100g 1,5x50m (75m2) | brand not stated by store (expected Masterfol); different model words (katuse, micro vs isocon); reference pack unspecified; titles only partly similar (61)
EH24-000768 | No exact match | Aluskate Leku-Pe 1,5x50m (75m2) | brand is not Ruukki (Leku); different model words (fix, katuse vs pe)
EH24-000769 | Needs review | Aluskate Leku-Pe 1,5x50m (75m2) | reference brand unverified; different model words (katuse, silver vs pe)
EH24-000770 | No exact match | Aluskate Leku-Pe 1,5x50m (75m2) | different model words (katuse, silver vs pe)
EH24-000771 | Needs review | Aluskate SBS Midapol EPP 3,5kg 1x10m | reference brand unverified; different model words (kärgkatte, liimiribaga, plano vs epp, midapol, sbs); reference pack unspecified; titles only partly similar (56)
EH24-000772 | Needs review | Aluskate SBS Midapol EPP 3,5kg 1x10m | brand not stated by store (expected Icopal); different model words (baltbit, lamekatuse vs epp, midapol); reference pack unspecified; store title lacks model code pf160; titles only partly similar (60)
EH24-000773 | Needs review | Tuuletõke Rewasi 100g 1,5x50m hingav | reference pack unspecified
EH24-000774 | Needs review | Tuuletõke Tyvek Pro 2508B 124g 1,5x50m hingav | reference pack unspecified
EH24-000775 | No exact match | Aluskate Leku Vent T+ 1,5x50m | different model words (hingav, linopore, viilkatuse vs vent)
EH24-000776 | Needs review | Aurutõke INTELLO 1,5x50m | reference brand unverified; different model words (aktiv vs intello); pack size 75 m² not stated by store; store title lacks model code sk2; titles only partly similar (67)
EH24-000777 | No exact match | Aurutõke INTELLO 1,5x50m | different model words (alpix, vapro vs intello)
EH24-000779 | Needs review | Aurutõke INTELLO 1,5x50m | reference pack unspecified
EH24-000780 | Needs review | Aurutõke INTELLO 3x50m | reference pack unspecified
EH24-000781 | Needs review | Aurutõke INTELLO X PLUS 1,5x50m | reference pack unspecified
EH24-000782 | Needs review | Aurutõke INTELLO X PLUS 1,5x50m | reference pack unspecified
EH24-000783 | No exact match | Aurutõke INTELLO 1,5x50m | brand is not Tyvek (Pro Clima)
EH24-000784 | No exact match | Aurutõke INTELLO 1,5x50m | brand is not Tyvek (Pro Clima)
EH24-000785 | No exact match | Aurutõke INTELLO 1,5x50m | brand is not Tyvek (Pro Clima)
EH24-000786 | No exact match | Aurutõke INTELLO 1,5x50m | brand is not Tyvek (Pro Clima)
EH24-000789 | Needs review | Aurutõkkekile 0,2mm 1500x3000mm (50m) | reference pack unspecified
EH24-000790 | Needs review | Aurutõkkekile 0,2mm 1500x3000mm (50m) | brand not stated by store (expected HJBUILDING); store title lacks: uv; pack size 150 m² not stated by store
EH24-000791 | No exact match | Aurutõkkekile 0,2mm 1500x3000mm (50m) | dimensions differ ([(3.0, 50.0, 0.2)] vs [(1500.0, 3000.0)])
EH24-000792 | Needs review | Aurutõkkekile Vario VapoBlock 0,2mm 3000x45000mm (135m2) | reference brand unverified; different model words (fortex, uv, vcl vs vapoblock, vario); reference pack unspecified; titles only partly similar (65)
EH24-000793 | Needs review | Aurutõkkekile Guttafol Antydrop 1,5x50m | reference pack unspecified
EH24-000794 | No exact match | Aurutõkkekile Guttafol Antydrop 1,5x50m | brand is not Masterfol (Gutta)
EH24-000796 | No exact match | Aurutõkkekile 0,2mm 1500x3000mm (50m) | dimensions differ ([(3000.0, 25000.0)] vs [(1500.0, 3000.0)])
EH24-000799 | No exact match | Aurutõkkelint 4564 Seal Band 100mm 15m | brand is not SIGA (Mira); different model words (aurutõkkemembraan, majpell vs aurutõkkelint, band, seal)
EH24-000803 | Needs review | Aurutõkkepaber PE 1,25x24m (30m2) | reference brand unverified; store title lacks: pap
EH24-000804 | Needs review | Läbiviigutihend Vario 100-110mm (2tk) | reference pack unspecified
EH24-000805 | Needs review | Läbiviigutihend Vario 125mm (2tk) | reference pack unspecified
EH24-000806 | Needs review | Läbiviigutihend Vario 160mm (2tk) | reference pack unspecified
EH24-000807 | Needs review | Läbiviigutihend Vario 200mm (2tk) | reference pack unspecified
EH24-000808 | Needs review | Läbiviigutihend Vario 50-75mm (2tk) | reference pack unspecified
EH24-000810 | Needs review | Pihustatav õhutõke AEROSANA VISCONN 600ml | 2 store products fit; prices differ
EH24-000817 | Needs review | Bituumenrullmaterjal Mida Light G 1x10m | reference brand unverified; different model words (euro, ruberoid vs bituumenrullmaterjal); store sells per roll, reference per linear m; titles only partly similar (63)
EH24-000818 | No exact match | Aluskate SBS Midafleks EPP 4,0 10m | different model words (midaflex, ruberoid vs aluskate, midafleks, sbs)
EH24-000819 | Not sold |  | no similar product in the store catalog
EH24-000820 | Not sold |  | no similar product in the store catalog
EH24-000821 | Not sold |  | no similar product in the store catalog
EH24-000824 | No exact match | Soojustusplaat FF-PIR ALK 30x600x1200mm sulundiga | different model words (fi vs alk, ff, pir, sulundiga); dimensions differ ([(30.0, 600.0, 2500.0)] vs [(30.0, 600.0, 1200.0)])
EH24-000825 | Needs review | Soojustusplaat XPS FL-300 100x585x1235mm poolsulundiga, 2,17m2 | brand not stated by store (expected Finnfoam)
EH24-000826 | Needs review | Soojustusplaat XPS FL-300 100x585x2485mm poolsulundiga, 4,36m2 | brand not stated by store (expected Finnfoam)
EH24-000827 | Needs review | Soojustusplaat XPS FL-300 50x585x1235mm poolsulundiga, 3,61m2 | brand not stated by store (expected Finnfoam)
EH24-000828 | Needs review | Soojustusplaat XPS FL-300 50x585x2485mm poolsulundiga, 7,27m2 | brand not stated by store (expected Finnfoam)

### Store pages that could not be read (19)

url | error
--- | ---
https://puumarket.ee/toode/kaubaalus-benders/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/katused/
https://puumarket.ee/toode/kaubaalus-betoneks-1200x1200/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/segud/
https://puumarket.ee/toode/kaubaalus-euro/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/
https://puumarket.ee/toode/kaubaalus-fibo-1000x1000/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
https://puumarket.ee/toode/kaubaalus-ikodor-1000x1200mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
https://puumarket.ee/toode/kaubaalus-ikodor-1200x1200mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
https://puumarket.ee/toode/kaubaalus-bauroc-1000x1200mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/katused/
https://puumarket.ee/toode/kaubaalus-onewood-3000x750mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/terrass/terrassilauad/puitplastkomposiit/
https://puumarket.ee/toode/kaubaalus-onewood-4200x450mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/terrass/terrassilauad/puitplastkomposiit/
https://puumarket.ee/toode/kaubaalus-rae-kivitehas-1200x1200mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
https://puumarket.ee/toode/kaubaalus-rae-kivitehas-800x1200mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
https://puumarket.ee/toode/kaubaalus-uninaks/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/segud/
https://puumarket.ee/toode/kaubaalus-onewood-4200x750mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/terrass/terrassilauad/puitplastkomposiit/
https://puumarket.ee/toode/kaubaalus-bauroc-roclite-800x1200mm/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/katused/
https://puumarket.ee/toode/kaubaalus-bauroc-stoneroc/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/katused/
https://puumarket.ee/toode/kaubaalus-columbia-kivi/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
https://puumarket.ee/toode/kaubaalus-sakret-800x1200/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/segud/
https://puumarket.ee/toode/kaubaalus-weber-segu-eur-epal/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/segud/
https://puumarket.ee/toode/kaubaalus-fibo-kivi/ | ValueError: no product data on https://puumarket.ee/tootekategooria/ehitusmaterjalid/plokid-ja-kivid/
