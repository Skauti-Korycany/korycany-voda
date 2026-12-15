# STAV - historie (archiv do 14. 11. 2026)

Původní znění docs/STAV.md po relacích, beze změn. Aktuální stav je v `docs/STAV.md`. Starší rozhodnutí mohou být nahrazena novějšími (u nahrazených je to v textu poznamenáno).

## 15. 12. 2026 - úvod bez "nevalidováno", odkazy u pramenů, kontrola srážek
- Z upozornění nahoře vypuštěno "Nevalidováno" (přání uživatele); v O modelu kap. 1 věta upravena na "Model je tedy zatím nevalidovaný". V popisu stránky pro vyhledávače a náhledy odkazů (meta description) slovo zůstalo.
- Historie kap. 3: pod grafy odkazy na data ČHMÚ (groundwater, historical/data/daily ✅ otevřeno), na naše CSV v `data/hydro` a na stránku ČHMÚ Podzemní vody ✅.
- Srážky 2026: soubory ČHMÚ `recent/data/daily/MM/dly-0-203-0-41701068002-2026MM.json` za leden až říjen porovnány s `denni.json`, shoda všech dnů. Měsíce I-X: 14,8 / 29,0 / 34,3 / 5,5 / 48,5 / 32,8 / 44,7 / 34,7 / 54,2 / 30,4 = 328,9 mm; XI 30,6 a XII (do 13.) 17,0 z náhradních stanic. Kontrola proti územním průměrům ČHMÚ za I-XI ✅: Koryčany 359,5 mm, Zlínský kraj 504 mm (70 % normálu), Jihomoravský kraj 349 mm (66 %).

## 16. 11. 2026 - fotopruhy
- Uživatel dodal 12 vlastních fotek 2400-2576 × 600-644 px (+1 menší 1225 px). Převod na WebP 1200 px (q74) a 2400 px (q60), ořez na 4:1.
- Rozmístění: Historie nahoře oblačnost; kap. 2 hladina Kyjovky, 3 Kyjovka, 4 suché stromy, 5 tekoucí voda, 6 odtékající voda (jen 1200 px); Můj pozemek malá tůň (mobil 80 px výška, ať mapa zůstane v obraze); Celé území velká tůň; Katalog bobří hráz; O modelu odtékající voda 2. Rezerva: koryto potoka, most přes vodu.
- Výška pruhu: záložky 110-200 px, kapitoly 90-140 px. prototyp/index.html dostává cesty `../web/foto/`.
- Kontrola headless 1366/390 px, světlý i tmavý, bez chyb a bez vodorovného posunu.

## 16. 11. 2026 (noc) - vzhled Historie: jednotná šířka a mezery

- Text měl strop 46rem (736 px), grafy plnou šířku panelu (1134 px). Sjednoceno: vše v Historii v jednom vystředěném sloupci 52rem (832 px), text řádky ~100 znaků, grafy se zmenšily blíž k návrhové šířce viewBox 720.
- Mezery: graf po legendě +1,8rem, blok "Výparu přibývá" +2,2rem, "Pro zvídavé" +1,4rem, vysvětlující boxy 2,2rem, kapitoly 3rem; klíčová čísla 4 v řadě. Obsah beze změny. Jen CSS v `build_dummy.py`.
- Kontrola Chromium 1300 px světlý/tmavý, 390 px: bez chyb, bez vodorovného posunu.

## 16. 11. 2026 (večer) - první dávka přepsaných textů z tabulky

- Rozhodnutí uživatele: "ne projekt" v upozornění nahoře záměrně vypuštěno; 🤔 = "AI odhad" ponecháno; odkazy na záložky sjednotit úsporně. Provedeno: nadtitulek "Historie · data ČHMÚ", "v Historii", "Katalog opatření" (nadtitulek katalogu a odkazy "→"), katalog "Spočítej je pro svůj dům", Celé území "Změnit u svého domu", nápověda tlačítka "Nejdřív spočítej svůj dům", O modelu Historie / Můj dům a pozemek; v Pro zvídavé "hledání adresy", "stejně jako u výpočtu pro jeden dům". Odkazy "Spočítej svůj pozemek →" ponechány. `stav.html` (2 zmínky "Jak bylo") beze změny, čeká na rozhodnutí o stav.html. Kontrola 1300/390 px bez chyb a posunu.

- Uživatel poslal `TEXTY-PRO-LAIKY_v01.xlsx` (uložen v `docs/`), vyplněno SP-002 až JB-012; skutečně změněno 7 řádků, ostatní shodné s původním.
- Propsáno do `build_dummy.py`: podtitul (SP-002), názvy záložek Historie / Můj dům a pozemek / Katalog opatření (SP-003, jen tlačítka; zmínky záložek v textech zatím beze změny), upozornění nahoře (SP-004, bez "ne projekt" a "Nic se neukládá" podle uživatele), rozbalené upozornění (SP-005), nadpis Jak bylo (JB-002), úvodní odstavec (JB-003) a kap. 1 (JB-010).
- Sloučeno s `main` (srážky po 25 letech a průměr posledních 5 let). JB-003 napsán proti starým obdobím 1921-1950 / 1991-2020: použita nová období z kódu (1921-1945, 2021-2025). JB-010 "historický normál ... podle WMO" ukazuje skutečný normál 1991-2020 (633 mm), "před sto lety" první úsek 1921-1945. Záložní úvod bez JS přepsán v duchu JB-003 (vlastní znění).
- `texty_laik_export.py` srovnán s novými texty a obdobími. Kontrola: Chromium 1300 px světlý, 390 px tmavý, bez chyb (kromě blokovaného externího zdroje), bez vodorovného posunu stránky; záložky na mobilu se posouvají uvnitř lišty.

## 16. 11. 2026 - laické texty v jedné tabulce pro přepis

Zadání: vytáhnout laické texty webu do jednoho přehledného souboru, původní a nový text vedle sebe.
- `tools/texty_laik_export.py` -> `docs/TEXTY-PRO-LAIKY.xlsx`. Listy: Návod, Společné, Jak bylo, Můj pozemek, Celé území, Katalog, Opatření, Dotace, O modelu. Sloupce: Č. (např. JB-012), Kde na webu, Druh textu, Původní text, Nový text (žlutý, prázdný), Tvoje poznámka, Poznámka k textu. Řádky v pořadí stránky, oddíly podle kapitol.
- Texty šablony a vět z JS opsané ručně (snímek k 16. 11.); čísla, která web doplňuje, jako `{popis}`; varianty oddělené `/`, krátké položky `|`. Opatření (název, název v Můj pozemek z `AKCE`, popis, hlavní věta, přenositelnost, rizika) a věty dotací se berou z `data/opatreni.json` při každém spuštění.
- Nevytahuje se obsah "Pro zvídavé", osy grafů, formulář Upřesnit čísla, důvody "Nehodí se" (EFF) a texty upozornění hráze z `web/jadro.js`.
- Web se nemění; kód zatím texty z tabulky nečte. Po vrácení vyplněné tabulky se nové texty přenesou ručně do `build_dummy.py` / `build_opatreni.py` podle čísla řádku.

## 16. 11. 2026 - srážky po 25 letech a průměr posledních 5 let

- Na žádost uživatele: Jak bylo místo 1921-1950 proti 1991-2020 ukazuje 25leté úseky od 1921 a jako aktuální číslo průměr posledních 5 úplných let (2021-2025, 655 mm). Úseky počítá prohlížeč (`JB.p1.useky`, `JB.p1.akt`), bez překryvu s posledními 5 lety.
- Změněno: klíčové číslo, úvodní věta, kap. 1, graf ročních srážek (čárky po 25 letech, barevná čárka posledních 5 let), poznámka pod grafem (doplněno, že průměr 5 let je orientační). Normál 1991-2020 dál pro letošek.
- Předpoklad: uživatel napsal 2020-2025; zvoleno 2021-2025 (5 let, rok 2020 patří do úseku 1996-2020; s rokem 2020 by vyšlo 677 mm).
- Kontrola: headless Chromium 1300 px světlý, 390 px tmavý, bez chyb (kromě blokovaného externího zdroje), bez vodorovného posunu.
- Pod grafem srážek odkaz na zdroj (CSV ČHMÚ Koryčany od 1920, složka předběžných denních dat); legenda opravena na "průměr 25 let" + "průměr posledních 5 let". Sloučeno do `main` po svolení uživatele.

## 15. 11. 2026 (noc) - laik / zvídavý na zbytku webu

Zadání: dotáhnout dvě úrovně textu mimo kap. 2 a 3 v Jak bylo. Vše v `tools/build_dummy.py`, výpočty beze změny, žádné číslo se nezměnilo ani nezmizelo, jen se přesunulo.

- **Jak bylo:** kap. 1 nová krátká věta (normál 1991-2020 proti 1921-1950), rozpětí let, klouzavý průměr a poznámka ke grafu pod "Pro zvídavé" (`jb-ch1-z`, `jb-l1-n`). Kap. 2: rozbalovací část vyjmuta z boxu výparu, přibyla do ní poznámka ke grafu (`jb-l2-n`). Kap. 4: prahy a poznámka ke grafu pod "Pro zvídavé" (`jb-l3-n`). Kap. 5: četnost dnů nad 40 mm po třetinách řady pod "Pro zvídavé" (`jb-lijak-z`), nahoře jen srovnání s běžným deštěm. Výhled: tři věty nahoře, rozpětí CzechGlobe, IPCC a zdroje pod "Pro zvídavé". Oddíl "Poznámky ke grafům" ve Více o tématu zrušen (poznámky jsou u kapitol), "Jak to číst" přejmenováno na "Pro zvídavé - pojmy, metody a odkud jsou data".
- **Můj pozemek:** "Jak se to počítá" -> "Pro zvídavé - jak se to počítá, jiný déšť"; zdroje srážek za 30 dní a metoda přítoku shora přesunuty tam; roční věta bez zdroje a značky; dlaždice bez značek původu (jsou v "Proč a jak"), vnořená část "Pro zvídavé - zdroje, cena, povolení, financování".
- **Celé území:** kap. 1 souhrn rozbalovací části; kap. 2 nahoře jen "jedna průmyslová střecha = N rodinných domů", počty, hektary a zdroj budov pod "Pro zvídavé" (`s-veta-z`); kap. 3 číslo odtoku bez odborných zkratek, mapa eroze jedna věta (`er-sum`), výhrady USLE (`er-sum-z`), tabulka ploch, "Jak se to počítá" a zdroje v nové rozbalovací části (zároveň opravena osiřelá značka `</details>` z 2. 11.); kap. 4 technický řádek hráze (kóty, sklon dna, kontrola profilu) v `h-tech` pod "Pro zvídavé", zdroj k bobrovi tamtéž; kap. 5 "Co to udělá" bez značky.
- **Katalog:** jedno číslo na dlaždici bez značky původu, úvodní poznámka odkazuje na "Proč a jak".
- **O modelu:** kratší úvod; kap. 2 metody po záložkách a konstanty pod "Pro zvídavé", legenda značek zůstala viditelná; kap. 3 tabulka zdrojů a licencí pod "Pro zvídavé".
- Kontrola: headless Chromium 1300 a 390 px, světlý i tmavý režim, všechny záložky a kroky 2-5 Můj pozemek, rozbalené i sbalené: bez chyb v konzoli, bez vodorovného posunu. Testy jádra nespouštěny (jádro beze změny).
- Výstup hráze (`h-tech`) vyzkoušen na jednom místě toku. Nevyzkoušeno: blok přítoku shora (vyžaduje vybranou parcelu).
- 16. 11.: sloučeno do `main` po svolení uživatele. O modelu kap. 1: odstraněno datum natvrdo, bod Jak bylo doplněn o prameny, Kyjovku a výpar Penman-Monteith.

## 15. 11. 2026 (večer) - zkrácení STAV.md a CLAUDE.md

Na žádost uživatele zkrácen kontext. Plné znění STAV.md před zkrácením je na konci tohoto souboru (oddíl "Archiv: STAV.md k 15. 11. 2026 před zkrácením"). Z CLAUDE.md přesunuty kap. 5, 6 a 10 beze změny do `docs/PIPELINE.md`. Testy jádra: přidán `package.json` a workflow `testy.yml`.

## 15. 11. 2026 - převod aplikace na Penman-Monteith, pravidlo laik / zvídavý (Claude Code, cloud)

- Rozhodnutí uživatele: převést celý nástroj na přesnější metody; informace dělit na rychlé jasné číslo pro laika a doplňující informace pro zvídavého.
- Ověření `et0_pm` proti `build_vypar.py`: 702 mm (shoda). Vliv náhrad na roční úhrn: bez svitu 729, bez vlhkosti 720, bez větru 701, bez všeho 765, HS 861 mm.
- První zkušební běh `pocasi.yml` na větvi spadl na konfliktu v `index.html` (souběh s `normaly.yml`); oprava pořadí kroků (commit dat -> pull --rebase -> build -> commit webu -> push). Druhý běh v pořádku: svit 349 dní ze všech tří stanic, 348 dní `pm`.
- Recent JSON ČHMÚ: sluneční svit je prvek `SSV`, VTYPE `00:00`, v hodinách.
- Letošek do 14. 11.: bilance -418 mm (HS dávalo -580 mm), možný výpar 766 mm.
- Graf bilance: popisek jen u největšího přebytku (kladných let je teď 10, popisky se překrývaly).

## 15. 11. 2026 - zpřesnění výparu (Claude Code, cloud)

- Zadání: zjistit, zda statistiku výparu zpřesní další zdroje dat. Ano: vítr a vlhkost Nemochovice (už stahované), sluneční svit Staré Město (od 2007, 19 km), Kroměříž, Strážnice, Holešov; měřené záření Holešov a Brno-Tuřany od 2013; výparoměry Kroměříž 1968-2015, Holešov 2014-, Brno 2006-.
- Vítr se měří v 10 m (meta2), přepočet na 2 m FAO-56 rov. 47 (× 0,748). Denní soubory: T/H/F `AVG`, TMA/TMI `20:00`, SSV `00:00`, RGLB_D `SUM` (kJ/m²), VY `06:00`.
- Svit pro Koryčany: Staré Město 6 705 dní, Strážnice 1 581, Kroměříž 753 (nejbližší stanice, která ten den měřila). Svit Kroměříže má mezery, doplněny z Holešova.
- Čísla viz STAV.md (Hotovo naposledy, zpřesnění výparu) a `data/vypar_rocni.json`.
- Důsledek: dosavadní tvrzení "minus ve 24 z 25 let" a "žízeň o 211 mm větší" jsou z HS nadsazená; stránka je zatím nese s viditelnou opravou, plný převod je další krok (0b).
- Bilance P - ET0 (PM) pro Koryčany 2001-2025 nemá trend (p 0,83); úbytek vody v pramenech tedy výpočet výparu sám nevysvětluje.

## 15. 11. 2026 - další zdroje dat, prameny a Kyjovka (Claude Code, cloud)

- Z cloudu jsou blokované všechny zdrojové servery i čtení stránek; průzkum proto běžel jako skript v GitHub Actions spouštěný pushem do větve `claude/**` (`inventura-zdroju.yml`, `hydro.yml`), výsledek bot commitne do téže větve.
- Inventura: prvky stanic ČHMÚ do 45 km (svit, vítr, vlhkost, záření, výpar), struktura opendata hydrologie, Open-Meteo (názvy proměnných ověřeny voláním), PVGIS, licence Intersucha (CC BY-NC-ND 4.0). Zápis `docs/VRSTVY.md` kap. 5a.
- Formát hydrologických souborů ČHMÚ: `tsList` s `tsConID` (YT týdenní vydatnost, YD denní, TT/TD teplota vody, QD denní průtok, HD stav, QK měsíční maximum, QM měsíční průměr); některé soubory jsou více JSON dokumentů za sebou, proto `vse_json()`.
- Roční průměry a trendy: prameny Koryčany 0,268 -> 0,103 l/s, Čeložnice 0,382 -> 0,188, Lovčice 0,501 -> 0,184, Staré Hutě 0,839 -> 0,230 (prvních proti posledním 10 úplným letům; p < 0,001); Kyjovka nad nádrží 100 -> 59 l/s (p 0,027, tau -0,22), pod přehradou p 0,78.
- Nadpis Jak bylo změněn na "Vody v krajině přesto ubývá" - původní zpráva uživatele, předtím nedoložená, teď doložená měřením.
- Neověřeno: příčina poklesu, případné změny jímání pramene, podmínky užití hydrologických otevřených dat (v popisech nejsou).

## 15. 11. 2026 - zpětná vazba od čtenáře, blok 1 a 2 (Claude Code, cloud)

Zpětná vazba: nadpis zjednodušující, moc údajů (návrh Stručně/Podrobně), widgety, "633 mm za rok" bez slova průměr, nesrozumitelných 858 mm výparu, chybí popis stanice, pojem normál, legenda grafu, "8 dní nad 35 °C" (čtenář čekal 28), svody v poměru.

Ověřeno v datech repa (normaly.json, denni.json, lineární regrese):
- srážky za rok: 1921-1950 625 mm, 1961-1990 610, 1991-2020 633, trend 1921-2025 p 0,59 (žádný); duben-září ani říjen-březen bez trendu;
- roční denní maximum bez trendu (p 0,69); roky s dnem >= 40 mm: 11 / 10 / 12 po třetinách řady;
- 2001-2025: teplota +0,48 °C / 10 let (p 0,011), ET0 +14 mm / 10 let (p 0,14), tropické dny +3 / 10 let (p 0,14), bilance P-ET0 bez trendu (p 0,95);
- 2026 do 14. 11.: 349 mm = 61 % normálu za stejné období, 28 tropických dní, 8 dní >= 35 °C (data byla správně, věta mátla).

Rozhodnutí uživatele: nadpis pevný a pravdivý, východisko jsou dlouhé řady a trendy, ne jeden rok; nestranně, jen čísla z dat; zpráva pro občana "začněme každý u sebe doma".
Odchylka od zadání: "extrémy jsou častější" místní data potvrzují jen u horka (náznak), u lijáků ne - v textu je to řečeno přímo, častější přívalové deště zůstávají ve výhledu (CzechGlobe, IPCC).

Změny v `tools/build_dummy.py` (podrobně STAV.md, Hotovo naposledy). `web/jadro.js` beze změny; `node web/test_jadro.js` v cloudu neběžel (chybí pngjs). Kontrola headless Chromium 1300 a 390 px, světlý i tmavý režim, bez chyb a bez vodorovného posunu.

## 15. 11. 2026 - úklid kontextu

- `docs/STAV.md` zkrácen na údaje pro další vývoj (hotové 14. 11., pořadí dalších kroků, platná rozhodnutí včetně přítoku, jezírka a mapy eroze, otevřené otázky). `CLAUDE.md` aktualizován (40 testů, `J.pritok`, líné načítání, 5,4 MB rastrů, mapa eroze, otevřené úkoly odkazují na STAV.md).
- Synchronizace s PC: Remote Control složka se z cloudové relace nezobrazila; nový `tools/aktualizuj_z_githubu.bat` (stáhne ZIP větve main, robocopy bez mazání, bez `.git`).

## Relace 14. 11. 2026 - drobné opravy rozhraní (Claude Code)

Prohlídka webu, seznam návrhů vylepšení a opravy, které nevyžadovaly rozhodnutí:
- Verze sjednoceny: hlavička a patička berou verzi a datum katalogu z `opatreni.json` (`meta.verze`, `meta.datum`), patička ukazuje datum posledního dne počasí. Dřív hlavička "v0.2 / katalog v0.8", patička "katalog v0.3, náhled 18. 10.".
- Počty domů: `rd_pocet` = rodinný dům + bydlení (1 076), stejně jako skupina "domácnosti" v kap. 2. Dřív kap. 1 1 075, kap. 2 1 076. Karta Domácnosti v "Kdo s tím může co udělat" píše "1 076 domů a 319 garáží a kůlen" místo "1 395 budov".
- Text "dvakrát denně" opraven na "čtyřikrát denně" (workflow běží 4×).
- Katalog: rychlá navigace po skupinách má popisek "Přejít na:" (není to druhý filtr, jen skok na skupinu); při jedné skupině se skryje.
- Sdílení: meta description, Open Graph (náhled pro Facebook, WhatsApp), ikona kapky, theme-color. Náhledový obrázek `docs/img/sdileni.png` (1200 × 630, snímek záložky Jak bylo).
- Ověřeno: headless Chromium 1300 a 390 px, světlý i tmavý režim, bez chyb v konzoli, bez vodorovného posunu.
- Data pro mobil: parcely, budovy, povodí a rastry (`Jadro.nacti`) se stahují až při otevření Můj pozemek nebo Celé území (`nactiMapovaData()` v `build_dummy.py`). Jak bylo, Katalog a O modelu dřív stahovaly ~13 MB navíc, teď jen index.html (~0,2 MB gzip). Ověřeno: výběr parcely, obnovení ze sdíleného odkazu, start s uloženou záložkou Celé území, krajina, bez chyb.
- Rastry `data/web/*.png` bezeztrátově překomprimovány (oxipng, beze změny typu barev, pixely ověřeny shodné): 6,6 -> 5,4 MB. `node web/test_jadro.js` VŠE OK. Pozor: nový běh `09_balicek_web.py` na PC zapíše zase větší soubory (jen velikost, ne obsah).
- **Opatření nad skutečným pozemkem (krok 1 z úkolu č. 1).** Rozhodnutí uživatele 14. 11.: nádrž na pozemku nabízet; upozornění na cestu přívalové vody klidným tónem.
  - Jádro: `J.pritok(bunky)` = povodí parcel zpětným D8 bez parcel samotných; `udolnice` (akumulace >= 1 ha), `tok` (>= 0,25 km²); 3 nové testy (40 OK).
  - Můj pozemek: řádek "Přitéká shora" v kroku 1, v kroku 3 informace (0,05-1 ha) nebo upozornění (od 1 ha, údolnice, potok) s objemem při zvoleném dešti a při 53 mm (u potoka bez 53 mm). Text podle uživatele, převedený na tykání jako zbytek aplikace. Poznámka, že ulice, kanalizace a ploty v terénu nejsou.
  - Průleh Z03: při přítoku vhodný i pod 3 % sklonu, v textu objem vody shora (nesčítá se, není z pozemku).
  - Nádrž T07 v Můj pozemek jako "Udělej jezírko nebo malou nádrž": 5 % zahrady (6-40 m²), 0,3 m volného prostoru 🤔, zadrží vodu ze střechy a dvora, potřebuje odpojený okap; od 100 m² zahrady; text o těsnění dna podle HSP, přepadu, cestě přívalové vody a potoku; povolení "ověř na úřadě" 💻. V katalogu zůstává T07 s ručním hlavním číslem.
  - O modelu a `docs/JADRO.md` doplněny.
- **Mapa eroze** v Celé území, kap. 3 ("Kde se z polí smývá půda"): USLE po buňkách 5 m jen na orné půdě uvnitř území modelu, A = R (průměr orné 65,9) × K × LS × C, P = 1. Tři přepínače: teď C 0,2 | bez orby, meziplodiny C 0,1 | + zatravnění údolnic (>= 1 ha) a svahů >= 7° C 0,01. Třídy do 2 / 2-9 / 9-20 / nad 20 t/ha (Gp od 7/2026 2 a 9 t/ha). Kontrola proti `usle_info.json`: C 0,2 průměr 10,7 vs 10,5 t/ha, nad 9 t/ha 46 vs 45 %; C 0,1 5,4 vs 5,3 a 18 vs 17 % (rozdíl = R jako průměr místo rastru). Hranice území čárkovaně, mapa se kreslí za ~0,1 s.
- Prověřeno a ponecháno: poznámka pod mapou v Můj pozemek je vidět, překryv byl jen artefakt snímku celé stránky (přilepená lišta "Dál"). `stav.html` beze změny (rozhodne uživatel: aktualizovat, nebo zrušit).


Aktualizováno: 4. 11. 2026 (příklady dobré praxe Otročínský potok k T04 a Jizbický les k T02 - sekce **Zdroje dobré praxe 4. 11.**); dříve 27. 10. 2026 (půdy VÚMOP HSP 2026 v modelu - sekce **Půdy VÚMOP v modelu**); dříve 25. 10. 2026 17:00 (sjednocení celé aplikace do stylu datové žurnalistiky: Jak bylo zeštíhlené, Můj pozemek, Celé území, Katalog s náčrtky, O modelu s dotacemi; stav.html aktualizován - sekce **Relace 25. 10. 2026 - shrnutí** a sekce pod ní); dříve 22. 10. 2026 21:00 (Jak bylo v produkci jako datový příběh - sekce **Jak bylo - datový příběh v produkci**); dříve 16:30 (Můj pozemek krok 4 jako hra: dlaždice s obrázky, ukazatel Kapka-Oáza, skutečný déšť 30 dní - sekce **Můj pozemek - krok 4 jako hra**; doplnění chybějících let z okolních stanic; Jak bylo: srozumitelné názvy grafů, kulaté osy, graf Horko se supertropickými dny, tropickými nocemi a letními maximy, workflow Normaly pocasi - sekce **Počasí - Jak bylo**, rozhodnutí 22. 10. relace 12 „Rešerše dobré praxe“ **uzavřena: bloky B, A, C, D hotové**, katalog v0.6 / JSON 0.8; sekce **Katalog - rešerše dobré praxe** níže. UX opatření hotovo 22. 10. (sekce **Opatření - UX výběru** níže). **Další chat**: rešerše zdrojů k biodiverzitě a krajině (oblast „Život a voda v krajině“) - uživatel chce doplnit; pak napojení EFF na skutečný pozemek.) Předtím relace 11 „Můj pozemek UX“ uzavřena, včetně večerních úprav: výchozí déšť 10 mm v celé aplikaci, pozemek jako východisko pro Celé území, texty kroků. ~~Další chat: rešerše dobré praxe do katalogu~~ blok B hotov 21. 10. Detail: záložka přestavěna na **průvodce po krocích (varianta A)** včetně hledání adresy RÚIAN a odkazu se stavem, sekce **Můj pozemek - průvodce** níže. Předtím relace 10 „Nádrže v jádru“ uzavřena: bloky O a P hotové - **území modelu rozšířeno k jezu před Mouchnicemi, 17,7 km²**; úpravy Jak bylo a Celé území; **další chat: přestavba Můj pozemek podle `docs/POZEMEK-UX-ZADANI.md`**; předtím relace 9 „Počasí“, sekce **Počasí - Jak bylo** níže). Hotovo dnes: stav.html, K návrhové srážky, L vážený odtok, M zeleň SCS-CN + roční bilance, D Kachník, povodňový plán, N USLE vč. prototypu, kritické body VÚV. **Nový samostatný chat „Koryčaňáci - jak bylo“ (počasí, ET₀, denní automatika): zadání v `docs/POCASI-ZADANI.md`.**

## Fáze: 1 a 2 hotové. Fáze 3 (jádro) rozpracovaná: v0.1 umí statistiku pozemku, SCS-CN po buňkách, povodí bodu, nádrž/poldr z DMR; chybí transformace vlny, bilance P-ET, USLE, napojení opatření.

### Hotovo
- Instrukce projektu (docs/00-instrukce-projektu.md).
- Blok A: seznam vrstev s ověřenými WMS adresami a licencemi -> docs/VRSTVY.md.
- Rešerše existujících platforem (16. 10.): hotový nástroj s "co kdyby" simulací pro ČR nedohledán.
- Blok C: katalog opatření v0.2 odsouhlasen 16. 10. (docs/KATALOG.md); kvantifikace Z+S, U+P, L+LES+T+C (docs/KATALOG-*.md).
- Blok C (část 3), 18. 10.: datový formát `data/opatreni.json` v0.3 (58 opatření, 81 zdrojů, 10 programů, 6 nástrojů, konstanty jádra); zdroj pravdy `tools/build_opatreni.py`. Popis: docs/DATA-FORMAT.md. **21. 10.: v0.5, 62 opatření, 115 zdrojů, příklady praxe (blok B rešerše, viz sekce Katalog - rešerše dobré praxe).**
- Návrh rozhraní v0.1, 18. 10. -> docs/ROZHRANI.md.
- Drátěný prototyp, 18. 10. -> `prototyp/index.html` (= `index.html` pro GitHub Pages): syntetický pozemek, skutečný katalog a vzorce; mapa ČÚZK; režimy Můj pozemek, Celé území, Katalog, O modelu. Generuje `tools/build_dummy.py`.
- Repozitář, 19. 10.: https://github.com/Skauti-Korycany/korycany-voda - struktura data/, tools/, prototyp/, docs/. GitHub konektor funguje, Claude pushuje přímo do main. GitHub Pages: https://skauti-korycany.github.io/korycany-voda/
- Inventura měření (16. 10.): hlásné profily Koryčany pod přehradou (kat. A, Povodí Moravy), Koryčany (Kyjovka) ř. km 75,69 a Koryčany (Stříbrník) kat. C město; čidlo u Kachníku (optické, jen epizody přívalů, před zádržným profilem). CSV Kachník 10. 7. - 16. 10. 2026 analyzováno (epizody 15. 7., 23. 7., 1.-2. 8., 8. 9., 11. 9., 17. 9.; propady = výpadky optiky).
- Srážkový normál: ~~Kroměříž 571,5 mm~~ nahrazeno 19. 10. stanicí ČHMÚ **Koryčany 632 mm** (1991-2020) - viz blok E.
- Regionální kontext ✅ (18. 10.): Plán dílčího povodí Dyje 2021-2027 pro povodí VN Koryčany bez retenčních opatření nad nádrží.
- Zásobník nápadů: docs/NAPADY-ROZHRANI.md (posuvníky škál; pole `vahy_skaly` v JSON).
- **Blok B část 1 (fáze 2), 19. 10. - terén hotov.** 12 listů DMR 5G (BUCO25-28, 35-38, 45-48; LAZ, CC BY 4.0) -> `repo\data\dmr\dmr5g_5m.tif` (5 m, EPSG:5514, float32, 1500 × 1600 buněk, 100 % platných, 6,29 mil. bodů, hustota 0,10 bodu/m², výšky 225-534 m). Rozsah: X -562500..-555000, Y -1178000..-1170000 = 17.108-17.221 E, 49.074-49.153 N (7,5 × 8 km). Náhled reliéfu zkontrolován (přehrada, niva Kyjovky, hřebeny Chřibů). Výstupy: `dmr5g_5m.tif` (jen na PC, .gitignore), `dmr5g_5m_hillshade.png` (kopie v docs/img/), `dmr5g_5m_info.json` a `dmr5g_5m_bounds.geojson` (kopie v data/). Skript `tools/01_dmr_grid.py`, spouštěč `tools/vyrob_teren.bat` (poklepání, instaluje knihovny, ~4 min).

- **Blok B část 2 (fáze 2), 19. 10. - rozvodnice hotovy (otestováno v Claude na skutečném dmr5g_5m.tif, 32 s).** Skript `tools/02_rozvodnice.py` + `tools/vyrob_rozvodnice.bat`: priority-flood vyplnění depresí, D8 směr, akumulace, sklon a expozice (Horn), údolnice >= 0,25 km², povodí k uzávěrovým bodům. Bez whitebox/pysheds (čistý numpy/scipy; whitebox stahuje binárku z webu, což u uživatele nemusí projít). Rastry v `repo\data\dmr\`: smer_odtoku, akumulace, sklon_deg, expozice_deg, deprese, povodi_id (.tif, mimo git). Do gitu: `data/povodi.geojson` (8 polygonů), `data/toky_dmr.geojson` (108 linií), `data/rozvodnice_body.json` (uzávěrové body, upravitelné), `data/rozvodnice_info.json`, náhledy `docs/img/rozvodnice_nahled.png`, `sklon_nahled.png`. Výsledky: hlavní povodí Kyjovka pod soutokem se Stříbrníkem **19,9 km²** (bod -559412, -1173982; nalezen automaticky po proudu od profilu Stříbrník), profil Kyjovka ř. km 75,69 = 13,7 km² (z toho pod přehradou 5,8 km² - **oříznuto východním okrajem rastru**), Stříbrník ř. km 1,07 = 4,2 km², Lískovec 0,4, Blišice 0,6, Jestřabice 0,7 km² (jen potůčky obcemi). Celý rastr odvodňuje 31,7 km² k výstupu Kyjovky na západním okraji (17.1099 E, 49.1314 N). Průměrný sklon 9,4°, 28,5 % buněk nad 12°. Souřadnice hlásných profilů ✅ edpp.cz (ORP Kroměříž): Kyjovka 75,69 = -558794,48/-1173991,39; Stříbrník 1,068 = -559180,53/-1174691,52; pod přehradou 77,76 = -556751,96/-1173879,95. Středy obcí ✅ cs.wikipedia: Lískovec 49.1236/17.1808, Blišice 49.1228/17.1656, Jestřabice 49.0919/17.1297, VN Koryčany 49.1167/17.1964.

- **Blok B část 3 (fáze 2), 19. 10. - budovy a toky hotovy.** `tools/03_vektory.py` + `tools/vyrob_vektory.bat` (čistý Python: xml.etree, sqlite3 + ruční WKB, bez geopandas). Vstupy ✅ atom.cuzk.gov.cz (CC BY 4.0, "žádné podmínky neplatí"): INSPIRE Budovy (BU) po obcích - Koryčany [588601] `services.cuzk.gov.cz/gml/inspire/bu/epsg-5514/588601.zip` (0,5 MB GML, EPSG:5514, 1 898 budov); INSPIRE Vodstvo HY-NET `openzu.cuzk.gov.cz/opendata/HY-NET/HY-NET.zip` (194 MB, GPKG, EPSG:3045, celá ČR; vrstvy HydroNode, WatercourseLink - **bez názvů toků**). Výstupy: `data/budovy.geojson` (1 487 budov v území modelu, půdorysy 25,4 ha; Koryčany 913, Lískovec 171, Blišice 22, 381 bez části obce; 957 RD = 11,5 ha střech, 75 průmysl = 6,5 ha, 303 garáže/kůlny, 44 bytové domy, 55 zemědělské, 40 veřejné; podle dílčích povodí: Kyjovka 75,69 = 600, Stříbrník 238, Lískovec 94, 555 mimo dílčí povodí), `data/budovy_info.json` (součty), `data/toky_cuzk.geojson` (140 linií v bboxu +200 m, 44 v území), náhled `docs/img/vektory_nahled.png`. Bez č.p., adres a ID budov. Vstupy na PC: `repo\data\588601\`, `repo\data\HY-NET\` (v .gitignore).

- **Veřejná stavová stránka**, 19. 10.: `stav.html` -> https://skauti-korycany.github.io/korycany-voda/stav.html (účel, území s interaktivní mapou povodí/toků/budov nad ZTM, co je hotovo, k čemu půdní data, zásady, zdroje). Určena jako odkaz do žádosti o data VÚMOP. Při změně dat ji aktualizovat (čísla jsou v HTML natvrdo).
- VÚMOP ✅ (vumop.cz/poskytovani-dat, 19. 10.): žádosti na data@vumop.cz (tel. 257 027 265), formální náležitosti web neuvádí, ceník neuvádí; **BPEJ je volně ke stažení u SPÚ** (aktualizace měsíčně; kontakt uveden na stránce), takže od VÚMOP žádáme hlavně HSP, erozní ohroženost a zamokřené půdy.

- **Blok B část 4a (fáze 2), 19. 10. - využití půdy hotovo.** `tools/04_vyuziti_pudy.py` + `tools/vyrob_vyuziti.bat`: ZABAGED polohopis přes **WFS ČÚZK** ✅ (`ags.cuzk.gov.cz/arcgis/services/ZABAGED_POLOHOPIS/MapServer/WFSServer`, WFS 2.0, GeoJSON, EPSG:5514, CC BY 4.0; limit 1000 prvků na dotaz a server ignoruje startIndex -> skript dělí bbox na čtvrtiny a slučuje podle GmlID). 25 vrstev staženo do `repo\data\zabaged\` (mimo git), vypáleno do mřížky DEM: `data/dmr/vyuziti_kod.tif` (uint8, legenda v `data/vyuziti_pudy.json`), vektor `data/vyuziti_pudy.geojson`, náhled `docs/img/vyuziti_nahled.png`. Území modelu 1 412,7 ha: les listnatý 465, smíšený 144, jehličnatý 36, druh neurčen 60 (les celkem 705 ha = 50 %), orná 261, TTP 153, zahrady 84, sady 37, křoviny 29, areály účelové zástavby 48, budovy 25,5 (INSPIRE BU, střed buňky), ostatní plocha v sídle 22, zeleň 13, komunikace 19 (silnice 7,2 / ulice 7,5 / cesty zpevněné 4,2; linie šířky 5 m), voda 1,1, bažina 0, nezařazeno 0,6. Součty i po dílčích povodích. Les podle druhu z vrstvy Lesní půda kategorizovaná (druh_k J/L/S, výška porostu).
- **Kontrola rozvodnic** ✅: vrstva ZABAGED `Rozvodnice` (povodí IV. řádu ČHP, 24 linií) -> `data/povodi_chp.geojson`. Hranice z DMR 5G se s oficiální rozvodnicí shoduje na západě, jihu i severu prakticky přesně; odchylky jen u hráze VN (naše dělení vs. ČHP). ČHP v území: 4-17-01-0680, 0690, 0710 (Kyjovka), 4-15-03-03xx (Jestřabice).

- **Blok B část 4b (fáze 2), 19. 10. - tabulka CN hotova.** `tools/build_cn.py` -> `data/cn_tabulka.json` (25 tříd = kódy využití půdy, 51 variant stavu, 10 odhadů), popis `docs/CN.md`. Zdroje ✅ Janeček a kol. 2012 (metodika ČZU; tab. 2.1 HSP, 2.2 HPJ->HSP, 2.3 CN pro IPS II; PDF na storm.fsv.cvut.cz) a ✅ USDA TR-55 (1986) tab. 2-2a/2-2c pro urbánní třídy. Kontrola: každý kód z vyuziti_pudy.json má řádek. Orientačně: vážené CN území modelu = 65 při HSP B, 77 při HSP C.

- **Blok B část 4c (fáze 2), 19. 10. - HSP a CN hotovy (náhradní HSP).** `tools/05_hsp.py`: BPEJ z **WFS SPÚ** ✅ (`geoportal.spucr.cz/api/open-data/wfs/wfs_bpej`, WFS 1.0.0, jen GML2, EPSG:5514, Fees none / AccessConstraints none; 172 polygonů v bboxu, parsování regexem bez GDAL) -> HPJ (2.-3. číslice BPEJ) -> HSP podle Janeček 2012 tab. 2.2; plochy bez BPEJ (lesy, intravilán) doplněny HSP nejbližší bonitované plochy = **odhad 48 % území** (681 ha), označeno v `hsp_zdroj.tif`. Výsledek území modelu: A 3 ha, B 796 ha, C 144 ha, D 470 ha. HPJ v území: 40/41 (svažité, 55 polygonů), 19/20 (pelozemě/těžké, 41), 08/11/10, 24/27, 49, 58, 22, 06; 17 polygonů kód 00 (bez bonitace). Výstupy `data/dmr/hsp.tif`, `hsp_zdroj.tif`, `hpj.tif`, `data/hsp_info.json`, `data/bpej.geojson` (1,5 MB), `docs/img/hsp_nahled.png`. Přepínač `--vumop <soubor>` pro data VÚMOP (GeoTIFF 1-4 nebo GeoJSON s atributem HSP) - nahradí BPEJ, zdroj = 3.
  `tools/06_cn.py`: `data/dmr/cn.tif` (CN = cn_tabulka výchozí × využití × HSP), `odtok_P20/40/60.tif`, `data/cn_info.json`. **Území modelu: vážené CN 72,0** (B 56 %, C 10 %, D 33 %); ilustrační déšť 40 mm -> Q 5,5 mm = 78 tis. m³, koef. 0,14; 60 mm -> 14 mm = 198 tis. m³. Dílčí: Kyjovka 75,69 CN 75,9 (Q40 = 7,1 mm), Stříbrník 65,2 (2,5 mm, les), Lískovec 79,0 (9,4 mm). Spouštěč `tools/vyrob_cn.bat` (05 + 06).

- **Blok E (krok 0), 19. 10. - srážky ČHMÚ hotovy** -> `docs/SRAZKY.md`. opendata.chmi.cz ✅ (`historical_csv` do 2025, `recent` 2026; formát ověřen z knihovny wetterdienst; z Claude je server blokovaný, skripty běží na PC). **V Koryčanech je manuální stanice ČHMÚ** (WSI 0-203-0-41701068002, 305 m, 1,2 km od středu území): denní úhrny 1920-2025, 88 úplných let, 2026 do 31. 8. Normál 1991-2020 **632 mm**; N2/N10/N100 denní (Gumbel, orientačně) 37/58/84 mm; max 114 mm (2. 7. 1954), 93,5 mm (12. 6. 2012). Staré Hutě (427 m, 9 km) 717 mm, N10 72 mm. Automatické stanice s 1h/10min daty: **Nemochovice (7,8 km) a Staré Hutě (9,4 km)**. Epizody Kachníku léto 2026: 14.-15. 7. (bouřka 14. 7. večer, 12 mm/h Staré Hutě 15. 7. 05 UTC), 1. 8. (21 mm/h a 10,8 mm/10 min jen u Nemochovic, Koryčany 5 mm), 8. 9. **bez deště na obou stanicích**, 11. a 17. 9. trvalý slabý déšť. Léto 2026 v Koryčanech VI-VIII 113 mm = polovina normálu. Skripty `tools/07_srazky_chmi.py` + `vyrob_srazky.bat`, `tools/08_srazky_recent.py` + `vyrob_srazky_2026.bat`; výstupy `data/srazky_chmi.json`, `srazky_stanice.json`, `srazky_2026.json`, `docs/img/srazky_nahled.png`; surovina `data/chmi/` (gitignore).

- **Blok F (fáze 3), 19. 10. - jádro v0.1 hotovo** -> `docs/JADRO.md`. `tools/09_balicek_web.py` (+ `vyrob_balicek_web.bat`): rastry -> `data/web/` (9 PNG pásem, 5,0 MB, `rastr.json` s polynomem WGS84<->S-JTSK, chyba < 2 mm). `web/jadro.js`: převody, SCS-CN (+ IPS I/III), rasterizace polygonu, statistika buněk (plocha, CN, sklon, využití, HSP, odtok po buňkách), povodí bodu (zpětné D8, 4,2 km² za 65 ms), nádrž/poldr (zatopení pod hladinou), vykreslení masky do Leafletu. `web/test_jadro.js` (node + pngjs): 22 testů OK, shoda s 06_cn.py (území modelu CN 72,0, P40 78 248 m³; Stříbrník 4,23 km², CN 65,2). `web/test.html`: zkušební prohlížeč (klik = povodí bodu nebo hráz, podklady CN/sklon/využití/HSP/akumulace), ověřen v headless Chromiu; **živě: https://skauti-korycany.github.io/korycany-voda/web/test.html**. Balíček vygenerován v Claude z rastrů staženým z PC (data/dmr), uživatel nic nespouštěl.

- **Blok G (fáze 3/4), 20. 10. - prototyp v0.2 na skutečných datech.** `tools/build_dummy.py` vkládá `web/jadro.js` a čte `budovy_info.json`, `cn_info.json`, `srazky_chmi.json`. Můj pozemek: klik -> sklon (DMR 5G, průměr v okruhu 15 m), půda A-D (BPEJ/HSP, s příznakem odhad), složení okolí 30 m (ZABAGED) jako nápověda; plochy střech/dvora zadává uživatel. Déšť navíc 58 mm (N10 Koryčany 🤔) a 94 mm (12. 6. 2012). Celé území: 957 RD, průměrný půdorys 120 m² ✅ ČÚZK BU, podíly sídel podle počtu budov v dílčích povodích, "Na co to nestačí" proti skutečnému území 1 412 ha a odtoku z CN (P20 12 876 m³). O modelu: srážky, N-leté úhrny, CN, odtok. Katalog v0.4: srážky 632 mm (zdroj `chmi_korycany`), nová konstanta `navrhovy_dest_denni_korycany` (Gumbel, značka odhad). Ověřeno v headless Chromiu (klik na TTP u Stříbrníku: sklon 1 %, HSP C z BPEJ). Jádro v0.1 opraveno 19. 10. večer: buňka hráze se nepočítá, příznak "pod rozlišením" (< 8 buněk), v test.html vidět klik i přichycený bod. **Uživatel: nádrže "nepovedené", zatím odloženo.**

- **Blok H, 20. 10. - katastrální parcely v prototypu.** `tools/10_parcely.py` + `vyrob_parcely.bat`: INSPIRE CP ČÚZK (CC BY 4.0) pro k.ú. Koryčany [669661], Blišice [669652], Jestřabice [659053], Lískovec [684881] (ve feedu ČÚZK jen "Lískovec"), ořez na území modelu -> `data/parcely.geojson` (3,4 MB; 7 013 parcel vč. Lískovce [684881] 2 481 parcel, 949 ha; 1 136 parcel s RD; parcelní číslo, k.ú., výměra, budovy a půdorysy z BU; bez vlastníků/LV/adres), `data/parcely_info.json`, `docs/img/parcely_nahled.png`. Prototyp: parcely a budovy se kreslí od zoomu 16; klik vybírá parcely (toggle, sčítá se: výměra, střechy = půdorysy budov, zeleň = zbytek po odečtení zpevněných, které zadává uživatel); sklon a půda z vybraných parcel. Zjištění: parcela s RD má medián 248 m² = stavební parcela (dům), zahrada je samostatná parcela - proto vícenásobný výběr.

- **Blok I, 20. 10. - odtok z krajiny v Celém území.** Panel "Pole, louky a les": histogram buněk území modelu (třída × HSP × údolnice ≥ 1 ha × svah ≥ 7°) z rastrů v prohlížeči (565 tis. buněk), odtok SCS-CN po třídách; scénáře mění CN podle `cn_tabulka.json` (Janeček 2012 tab. 2.3): P04 půdoochranné technologie, P01/P03 vrstevnicově + pásy, P06 zatravnění svažité orné (> 7°), P05 zatravnění údolnic, stav lesa, stav pastvin. Kontrola: "teď" = 12 876 / 78 248 m³ při 20 / 40 mm = přesně 06_cn.py. Příklad: 50 % orné vrstevnicově + údolnice při 40 mm = -6 442 m³ (-8 %). Třídy pod 5 ha sloučeny. Eroze, vlna a výpar se nepočítají (napsáno v textu).

- **Blok J, 20. 10. - velké střechy v Celém území.** Panel "Velké střechy - kdo rozhoduje o nejvíc vodě": všech 1 487 budov podle účelu (RÚIAN), střechy ha, m³ na zvolený déšť, průměr na budovu, kdo rozhoduje, opatření z katalogu. Klíčová čísla: 75 průmyslových budov 6,5 ha střech = 56 % plochy střech 957 RD; průměrná průmyslová střecha (862 m²) = 7 domů; veřejné 40 budov 1,3 ha, zemědělské 55 budov 2,8 ha. Kam střechy odvádějí vodu, v datech není.

- **stav.html aktualizován 20. 10. večer** (relace 8): srážky ČHMÚ, CN/odtok s čísly, jádro, parcely, prototyp v0.2, žádost VÚMOP jako odeslaná; nové KPI 632 mm, CN 72, 7 013 parcel; náhledy srážek a parcel. Mapa beze změny.
- **Blok K, 20. 10. - návrhové 6hodinové srážky N2-N100 pro Koryčany hotovy** -> `docs/SRAZKY.md` (nová sekce). Zdroj ✅ Kavka a kol. 2023 (certifikovaná metodika 2/2023/SPU/O, ČVUT+ČHMÚ+ÚFA+Sweco), data z WPS `rain1.fsv.cvut.cz/services/wps` (proces d-rain6h-timedist; z Claude blokováno, dotaz šel přes prohlížeč v aplikaci; GML2 v EPSG:5514, jeden N na dotaz, jinak 502). **Koryčany 6h: N2 32,2 / N5 44,3 / N10 53,2 / N20 62,6 / N50 76,0 / N100 87,0 mm** (ČR průměr 29/39/46/53/64/73); území homogenní (N10 52,9-53,4 mm). Tvary A-F (podíl pro N10: C 35 %, B 21, E 19, D 13, A 9, F 3), qAPI 0,18-0,41, průběhy 5 min. Skript `tools/build_navrhove_srazky.py` (WPS nebo `--offline`), `data/navrhove_srazky.json`, `data/navrhove_srazky_tvary_raw.csv`. Katalog v0.4: zdroj `cvut_rain_2023`, konstanta `navrhovy_dest_6h_korycany` (ověřeno); Gumbel denní zůstává jako odhad pro srovnání. Prototyp: **přepínač deště častý / vzácný / extrémní = N2 32 / N10 53 / N100 87 mm (6 h)** v Můj pozemek i Celé území, výchozí N10 (rozhodnutí uživatele 20. 10.); "Další": 20 mm liják, 26 mm/60 min ČSN, 94 mm 12. 6. 2012. Ad hoc 40/60 mm a Gumbel 58 mm z nabídky vyřazeny (kontrola proti 06_cn.py zůstává v testech). Licence dat portál neuvádí.

- **Blok L, 21. 10. - jádro v0.2: odtok vážený přes tvary deště a stav nasycení.** `web/jadro.js`: `vahyCN(qAPI)` (Kavka 2023 tab. 6, hranice intervalů „do včetně“), `vahaCN3(podil, qAPI)`, `odtokVazeny(...)`; `statBunek` počítá i CN3 (`Q_mm_cn3`, `objem_m3_cn3`). Testy 30 OK, vč. reprodukce příkladu Stašov z metodiky (V_CN2 1 232, V_CN3 2 127, V_výsl 1 333,8 m³ na 0,6 m³) - tím ověřen i Hawkinsův vztah CN3 (81 -> 90,7). Území modelu N10 53 mm: CN2 152 / CN3 332 / **vážené 189 tis. m³** (koef. 0,25); váha CN3 Koryčany N2/N10/N100 = 0,25/0,20/0,21. Prototyp: panel „Pole, louky a les“ počítá vážený odtok u N2/N10/N100 a v textu ukazuje rozpětí vlhká-nasycená; u ostatních dešťů jen CN2. Kontrola 20 mm = 12 876 m³ = 06_cn.py. Docs: JADRO.md.

- **Blok M, 21. 10. - Můj pozemek: zelené plochy přes SCS-CN místo součinitele.** Uživatel: součinitel C dával odtok i z lehkého deště, což je špatně postavené. Nově `greenRunoff()` v build_dummy.py: CN2 zahrady podle půdy A-D (cn_tabulka třída 7, nový výběr „hlavně trávník / trávník se záhony“), úprava na sklon Sharpley & Williams 1990 (EPIC) 💻 (vztah z paměti, online nedohledán v plném znění, v ČR neověřen; referenční sklon 5 %), Ia = 0,2 S -> déšť do Ia se vsákne celý (B trávník 4 %: 34 mm; D: 13 mm), u N2/N10/N100 vážení CN2/CN3 jako v krajině. V tabulce se ukazuje CN a práh vsaku. Roční odtok ze zeleně: už ne C × 632 mm; počítá se SCS-CN po dnech z histogramu denních úhrnů 1991-2020 - **histogram přidán do `tools/07_srazky_chmi.py` (`histogram_denni_1991_2020`), uživatel musí znovu spustit `tools\vyrob_srazky.bat`** (data jsou v cache, běh ~1 min), pak `build_dummy.py`. Sklonová úprava CN 21. 10. 9:20 zase odstraněna (viz Rozhodnutí). Hotovo 21. 10. 8:50: uživatel spustil bat, histogram pokrývá úplné roky 1991-2019 (29 let, 131 dní se srážkou/rok, součet 622 mm vs normál 632). Roční odtok SCS-CN (střed binu): trávník A 0 / B 1,4 / C 9 / D 21 mm/rok; pro srovnání CN 98 = 325 mm/rok = 51 % (součinitel střechy 1,0 dává 632 - střechy zůstávají na součiniteli). Prototyp: 300 m² trávníku B = 0 m³/rok, D = 6 m³/rok. Střechy a zpevněné plochy zůstávají na součinitelích ČSN.

- **Blok D, 21. 10. - reakce Stříbrníku u Kachníku na déšť, léto 2026 hotova** -> `docs/MERENI.md`. Hladina z čidla VOX 5157 (hlásný profil C, u vpusti do rybníka Kachník - upřesnil uživatel; export CSV bez přihlášení z hladiny-vox.pwsplus.eu, 20 min, místní čas) + hodinové srážky Nemochovice/Staré Hutě. Skript `tools/build_kachnik.py` -> `data/kachnik_2026.json`, `docs/img/kachnik_nahled.png`, `kachnik_udalosti.png`; surová hladina `data/kachnik_2026_rle.txt`. 9 epizod: max **+24 cm** (14.-15. 7., 71 cm; SPA 1 = 100 cm), bouřka 1. 8. (21 mm/h Nemochovice) +10 cm za 3,7 h a za 12 h pryč; zpoždění vrcholu 4-7 h u plošných dešťů, < 1 h u přeháněk; deště do 5 mm bez odezvy. **8. 9. vyřešeno = šum čidla**; propady kolem 16:40-17:20 = optický artefakt (slunce); 27.-28. 7. a 21.-23. 8. = poklesy bez deště, příčina nedohledána (čidlo není u stavidla), vyřazeno. Do Stříbrníku nad čidlem ústí střešní svody z ul. Lhotka = rychlá špička i při zadržení na trávnících (uživatel). SCS-CN dává pro 20 mm na Stříbrníku nulový odtok, potok přesto +24 cm - špičku dělá intravilán a niva (model objem nelže, hladinu nepředpoví). Čidlo pod přehradou (36897, soubory od uživatele) = řízený odtok, nepoužitelné; „PMO nad přehradou“ bez dat.

- **Povodňový plán Koryčan prošel 21. 10.** -> `docs/POVODNOVY-PLAN.md`. Klíčové: profil A pod přehradou Q100 33,2 m³/s (27,5 km², evid. list ČHMÚ ✅), SPA = 4,8/8,1/12,3 m³/s, měrná křivka existuje (sap.pmo.cz, 15 cm = 0,024 m³/s); Stříbrník = jediné místo „bleskové povodně“ v POVIS; 2 kritické body VÚV v lese (111 a 326 ha, dohledány 21. 10., viz níže); **srážkoměry VD Koryčany (Povodí Moravy, 1 km od hráze) a Nemotice (automatická, 4 km, hladiny.cz)** - blíž než stanice ČHMÚ, data zatím neotevřena; mostek na silnici 43231 omezuje odtok; Stříbrník spravují Lesy ČR; 2010 Kyjovka na 10-20letém průtoku, sesuv silnice II/432.

- **Blok N, 21. 10. - USLE pro ornou půdu hotov** -> `docs/USLE.md`. R faktor: místo klikání v kalkulačce **stažen rastr VÚMOP/ČHMÚ „R faktor 2022“ (okres Kroměříž, 5 m, podmínky užití žádné)** ✅ přes prohlížeč v aplikaci (uživatel souhlasil, 83 MB zip -> `data/vumop/R-2022-CZ0721.tif`, mimo git, kopie i na PC). Území: R 62-71, průměr 66 (Janeček paušál 40). K z HPJ (Janeček tab. 1.5 ✅⏳), LS McCool z DMR (l z akumulace, strop 300 m, m Wischmeier 💻), C scénáře, P 1. Skript `tools/11_usle.py` + `vyrob_usle.bat`, `data/usle_info.json`, náhled. **Orná 260 ha: C 0,2 -> průměr 10,6 t/ha/rok, 46 % plochy nad Gp 9; nad 12 % sklonu (106 ha) 17 t/ha**; zatravnění 0,5. Katalog: konstanta `usle.R_korycany`, zdroj `vumop_r2022`. **Zapojeno do prototypu** (21. 10. 11:00): nová pásma balíčku `data/web/usle_ls.png` + `usle_k.png` (jen orná, 0,6 MB; 09_balicek_web.py je přidává automaticky, když existují tify), panel „Pole, louky a les“ má sloupce „eroze teď / scénář t/rok“ a text s t/ha vs Gp; scénáře: P06/P05 zatravnění C 0,01, P04 C 0,1, P01 C 0,1 × P 0,65/0,9. Kontrola: teď 2 750 t/rok = 11_usle.py; 100 % P06 -> 1 047 t/rok.

- **Kritické body VÚV dohledány, 21. 10.** (uživatel souhlasil se stažením shapefile ČR z heis.vuv.cz, CC BY 4.0 ✅): `data/kriticke_body.geojson`, popis v `docs/POVODNOVY-PLAN.md`, zobrazeno v mapě `stav.html` (+ řádek „Přívalové povodně“). KB 41 202 864 = horní Stříbrník 326 ha (naše DMR 325 ha, shoda), KB 41 202 859 = lesní údolí východně od středu města 111 ha (DMR 112 ha). Oba 0 % orné -> opatření LES + retence v údolnici nad intravilánem. Zároveň nezávislá kontrola našich rozvodnic.

- **Blok O, 21. 10. - nádrže v jádru v0.3 (oprava podle zpětné vazby)** -> `docs/JADRO.md` kap. Nádrže. `tools/14_toky_vypaleni.py` + `vyrob_toky.bat`: toky ČÚZK HY-NET vypáleny do DMR (−2 m, jen pro směr odtoku), D8 a akumulace znovu; odchylka toků od D8 nad 15 m 7,2 % -> 1,9 %. Výstupy `data/web/toky.json` (44 linií, body po 5 m: plocha povodí, kóta dna, návaznosti), pásmo `data/web/smer_v.png` (09_balicek_web.py ho přidá, když existuje `smer_vypaleny.tif`), `data/toky_vypaleni_info.json`, náhled `docs/img/toky_vypaleni_nahled.png`. `web/jadro.js` v0.3: hráz jen na toku ČÚZK (klik do 60 m), osa kolmo na tok až k terénu nad korunou (max 300 m), 2 buňky široká; povodí ≥ 0,25 km² = zátopa DMR uvnitř povodí hráze (D8 po vypálení); menší toky a rokle se zátopou pod 20 buněk = **tůň/poldr v údolnici** z příčného profilu a sklonu dna, objem jako rozsah A·L/3 až A·L/2, obrys klín podél toku; varování: hráz neuzavírá údolí, přeliv přes sedlo, pod rozlišením. `web/test.html` ukazuje toky, osu hráze, obrys tůně, rozsahy a varování (ověřeno v headless Chromiu). Testy 36 OK. Prototyp (index.html) přegenerován jen kvůli novému jádru, nádrže v něm zatím nejsou a `smer_v`/`toky.json` nenačítá. Balíček web 6,2 MB (+0,66 MB `smer_v`, jen pro test.html).

- **Blok P, 21. 10. - území modelu rozšířeno k jezu na Kyjovce před Mouchnicemi** (uživatel: soutok Stříbrníku s Kyjovkou a přirozené mokřiny v nivě v modelu chyběly). Jez ✅ ZABAGED (vrstva Přehradní hráz, jez; fid 28465260641910784) X -560508, Y -1173975 = 49,1121 N, 17,1403 E. Hlavní bod v `data/rozvodnice_body.json` přepsán (polomer 40 m). **Celé povodí k jezu 23,5 km², území modelu 17,7 km² (dřív 14,1)**; přibyla niva Kyjovky od Koryčan k jezu, soutok Stříbrníku (podle toků ČÚZK 550 m nad jezem, 49,1121 N, 17,1478 E) a povodí potoka od Blišic (orná). Přepočteno vše: 02 rozvodnice, 03 budovy (1 631, RD 1 075, půdorysy 27,8 ha), 04 využití (orná 545 ha, les 711 ha = 40 %, TTP 173, bažina 0,19 ha), 05 HSP (B 61 / C 12 / D 27 %, odhad 38,5 %), 06 CN (72,5; P20/40/60 = 15 / 99 / 253 tis. m³), 10 parcely (+ k. ú. Mouchnice [699969] kvůli nivě u jezu; 9 537 parcel), 11 USLE (orná 545 ha, C 0,2: průměr 10,5 t/ha/rok, 45 % nad Gp 9, 5 724 t/rok), 14 toky (58 linií), 09 balíček, aplikace, stav.html, testy 37 OK. **Rozpor u ústí Stříbrníku vyřešen**: oba soutoky (podle terénu i podle ČÚZK) jsou teď uvnitř území. Vstupy: ZABAGED a toky HY-NET stáhly GitHub Actions (`.github/workflows/stahni-vstupy.yml` + `tools/stahni_vstupy.py`, větev `vstupy`, surová data jen tam); BPEJ západního pásu přes prohlížeč v aplikaci (SPÚ blokuje GitHub i Claude), sloučeno do `data/bpej/bpej_wfs.gml` (+54 polygonů, deduplikace podle kódu a výměry, souřadnice zjednodušené na 4 m / 1 m). R faktor z `Stažené soubory\R-2022-CZ0721-Kromeriz.zip`. Budovy jen obec Koryčany (Mouchnice v nivě budovy nemá).

- **Zadání „Koryčaňáci - jak bylo“ (21. 10.)** -> `docs/POCASI-ZADANI.md`: denní automatický sběr srážek/teplot/výparu (ČHMÚ Koryčany + Nemochovice, PMO KS Koryčany, Nemotice, VOX) přes GitHub Actions jako **vstupní záložka „Jak bylo“ osvětové aplikace** (index.html), ne samostatný web - rozhodnutí uživatele. Pokračuje v novém chatu; tady se dál řeší model.

### Rozpracováno
- ~~Můj pozemek - UX přestavba~~ hotovo 21. 10. (relace 11, sekce níže). Čeká na zkoušku uživatele na telefonu.
- **Drobnosti relace 10 (hotové, 21. 10. odpoledne)**: Celé území - panel „Hráz na potoce“ (výška 0,5-4 m, vlastní výběr deště, informace o vodním díle nad 2 m a TBD nad 1 m a 1 000 m³, zelená poznámka o bobrovi), výchozí déšť 20 mm, Velké střechy sloučené skupiny „domácnosti“ (RD + bydlení) a „obchody a služby“ (obchod + kancelář + obchod a služby), řazení podle plochy. Jak bylo - aktualizace na samostatném řádku, letošní neúplný rok 2026* v obou dlouhých grafech (srážky do 19. 10. 294 mm = 55 % normálu za stejné období; bilance -613 mm, horší než celý 2018), 3 nejsušší (seschlá barva --dry) a 3 nejdeštivější roky, deficit bilance seschle, karta tropických dní rudě, výrazný modrý box „Co z toho plyne pro pozemek“ s prokliky na Můj pozemek a Katalog, výchozí období detailu 90 dní + nápověda u prázdného srovnání ročníků.
- **Žádost VÚMOP odeslána 19. 10. 2026** (data@vumop.cz, z adresy oddílu): vektor hydrologických skupin půd (mapa velkého měřítka, metadata ID 5cc1bdc2-de34-4eee-a439-41420a000319), správní území obce Koryčany + obal ~500 m, SHP/GPKG v EPSG:5514; dotazy na licenci pro veřejnou webovou aplikaci, zpoplatnění nekomerčního užití a HSP pro lesy mimo ZPF. Odkaz na stav.html v textu. Čeká se na odpověď. Erozní ohroženost a zamokřené půdy v žádosti nejsou - případně druhá žádost po odpovědi.
- **Nádrže v0.3 - čeká na vyzkoušení uživatelem**: v aplikaci záložka Celé území -> panel „Hráz na potoce“ (od 21. 10. odpoledne; výška 0,5-4 m, nad 2 m červené varování vodní dílo), technicky i v https://skauti-korycany.github.io/korycany-voda/web/test.html. Opraveno podle zpětné vazby 21. 10. (tvar zátopy, malé toky, horní Stříbrník) - blok O.
- ~~Kde Stříbrník ústí do Kyjovky~~ vyřešeno rozšířením území k jezu (blok P). Původní poznámka: podle toků ČÚZK HY-NET teče Stříbrník městem dál na severozápad a do Kyjovky ústí až za západním okrajem území modelu (≈ 17,149 E), kdežto D8 z terénu ho spojuje s Kyjovkou dřív - na tom stojí hlavní profil „pod soutokem“ (19,9 km²) a hranice území modelu. Po vypálení toků by profil měl jen 14,7 km² (Stříbrník by do něj nepatřil). Globálně se proto nevypaluje (povodí a čísla CN zůstávají). Rozhodnout s uživatelem („ústí u Petrželky“ - kde přesně?).
- Chybějící podklady od uživatele: NOO 2026 (XLSX) a NOO 2025_2; seznam platných SPPK (aopk.gov.cz/platne-standardy); znění vodního zákona (e-Sbírka) § 15b, 17, 46, 47, 55; nejbližší stanice ČHMÚ; text ČSN 75 9010.
- Data z měření: uživatel požádá Povodí Moravy - do žádosti: srážkoměr VD Koryčany (10min/1h, 2026+), přítok/odtok VD, měrná křivka profilu pod přehradou, parametry nádrže. Text žádosti na vyžádání (vzor: žádost VÚMOP z 19. 10.).
- Srážkoměry VD Koryčany (sap.pmo.cz, KS Koryčany id=60) a Nemotice (hladiny.cz cs=50089) otevřeny 21. 10. přes prohlížeč ✅: oba jen posledních 24 h / 10 h, bez archivu -> historie jen žádostí (Povodí Moravy, obec Nemotice). Možnost: denní automatický zápis 24h tabulek do repozitáře (naplánovaná úloha), tím vznikne vlastní archiv od teď.
- Zpětná vazba k prototypu (tón textů, pořadí kroků, síla "Na co to nestačí") - čeká na uživatele.
- Otevřené body rozhraní (ROZHRANI.md kap. 6).

### Další kroky (pořadí)
0. ~~srážková data~~ hotovo 19. 10. (blok E). Zbývá: licence otevřených dat ČHMÚ (otevřít podmínky na opendata.chmi.cz, zapsat do VRSTVY.md); srážkoměr VD Koryčany do žádosti na Povodí Moravy.
1. ~~Můj pozemek UX~~ hotovo 21. 10. (relace 11). Teď: zkouška uživatele na telefonu, pak model: Volné bloky: (d) nádrže - oprava podle zpětné vazby (viz níže); žádost Povodí Moravy (text: srážkoměr KS Koryčany 2026, přítok/odtok VD, měrná křivka, parametry nádrže); napojení opatření katalogu na skutečný pozemek (EFF -> statPolygon); mapa eroze v prototypu; stav.html průběžně.  ~~(a) stav.html~~ ~~(a2) vážený odtok v jádru~~ hotovo. ~~(a3) zeleň SCS-CN~~ hotovo 21. 10. (blok M vč. roční bilance). ~~(b) USLE~~ hotovo 21. 10. vč. prototypu (mapa eroze v prototypu zatím ne - jen čísla); (c) transformace vlny poldrem; ~~(d) nádrže v jádru~~ hotovo 21. 10. (blok O) - navazuje: zpětná vazba uživatele v test.html, pak nádrž/tůň do prototypu (Celé území nebo Můj pozemek u potoka); (e) validace proti měření - až data Povodí Moravy nebo vlastní srážkoměr. Průběžně: zpětná vazba uživatele k prototypu v0.2 (parcely, sklon, půda, krajina, velké střechy). Nezapomenout: `tools/build_dummy.py` je zdroj pravdy pro index.html i prototyp/index.html (oba se generují, nikdy needitovat HTML ručně); po změně dat (`budovy_info.json`, `cn_info.json`, `srazky_chmi.json`, `cn_tabulka.json`, `opatreni.json`) znovu spustit.
2. ~~Návrhové úhrny N-letých dešťů pro Koryčany~~ hotovo 20. 10. (blok K). Zbývá: krátké úhrny 15/60 min pro vsak (ČSN 75 9010 pro Koryčany místo příkladu Brno) - z tvarů A-F jen orientačně.
3. Až přijde VÚMOP: `--vumop` v vyrob_cn.bat, přepočet, porovnat s BPEJ odhadem.
4. Názvy toků do toky_cuzk.geojson: z INSPIRE HY-P (ČÚZK) nebo DIBAVOD A02 (NAZ_TOK) - až bude potřeba v rozhraní.
5. ~~Blok D~~ hotovo 21. 10. Navazuje: po zimě/jaru znovu stáhnout hladinu a `recent` ČHMÚ (skript bere celé období automaticky); případně měrná křivka u stavidla (hladina -> průtok) se školou.
6. Uživatel ověří WMS označené ❌ ve VRSTVY.md (LPIS MZe, katastr ČÚZK, CENIA vojenská mapování); napíše na data@vumop.cz (HSP, BPEJ, zamokřené půdy).
7. Dotační okna: AOPK OPŽP ZMV 17. výzva 20. 10. - 3. 11. 2026; OPŽP 105 do 17. 12. 2026.

## Katalog - rešerše dobré praxe (relace 12, 21. 10. 2026)

### Hotovo
- **Blok B (voda na pozemku a domě)**: rešerše v `docs/KATALOG-RESERSE.md` (Německo, Rakousko, Slovensko, Maďarsko, Nizozemsko, Belgie, Francie, Polsko; pro šedou vodu a olly i Austrálie a aridní zdroje, kde ze střední Evropy měření chybí). Odsouhlaseno uživatelem 21. 10.
- Katalog **v0.3 / JSON 0.5**: 62 opatření (+Z12 olla, +Z13 suchomilný záhon, +S05 šedá voda, +S06 dešťová voda na WC), 115 zdrojů (+34), 105 kvantifikací, 21 příkladů dobré praxe u 10 opatření. Doplňky k Z01, Z02, Z04, Z05, Z06, Z09, Z11, S01, S02 (nové doklady účinku: osázená mulda +1/3 vody ✅⏳ LWG; propustné povrchy po 4-7 letech 90 % funkčních ✅⏳ NRW; mulč -50 % výparu ✅ DWD; organická hmota +1,16 mm/100 mm na 1 % C ✅ Minasny 2018, na jílu nejméně; popínavka -6,5 až -7 °C povrch stěny ✅ Blake 2021; svedení na zeleň -30 % odtoku ze zpevněných ploch ✅ Lakhi 2025).
- **Nová pole** v `opatreni.json`: `priklady[]` (kde, kdy, kdo, co, mereno, zdroj, znacka), `prenositelnost`, `rizika` (DATA-FORMAT.md v0.4). Zápis doplňků funkcí `doplnit()` na konci `build_opatreni.py`.
- **Aplikace**: v kartě opatření (Můj pozemek, Celé území - kontext, Katalog) rozbalovací blok **„Kde to funguje (n)“** s příklady, odkazy, značkami a texty přenositelnost/rizika; nové EFF texty Z12, Z13, S05, S06 (S06 počítá úsporu pitné vody 4 os × 17-26 l/den a navíc zadržený objem proti nádrži 1 m³). Zkontrolováno v Chromiu 1280 px i 375 px, bez chyb v konzoli; `node web/test_jadro.js` VŠE OK.
- **Blok A (horko v obci)**, 21. 10. večer: katalog **v0.4 / JSON 0.6**, 65 opatření (+U08 mlžení jen při akcích, +H01 chladná místa a varování, +H02 stínění), nová kategorie místa **H**, 132 zdrojů, 35 příkladů u 16 opatření. Klíčový zdroj CzechGlobe/UPOL (TAČR 2021) ✅: stín stromu -8,3 až -10,9 °C pocitově, vzduch jen -0,4 až -2,1 °C, kropení -1,3 až -3,1 °C na 20 min, mlžení -1,2 °C u sebe, kašny skoro nic, trávník -0,9 °C. Z06 vzduch přepsán z EPA „až 5 °C“ na 0,4-2,1 °C (ČR). Aplikace: filtr H v katalogu, nové karty; Chromium 1280/375 px bez chyb; test VŠE OK.
- **Blok C (veřejný prostor, škola)**, 22. 10.: katalog **v0.5 / JSON 0.7**, 66 opatření (+U09 plán HDV obce, kontextové), 146 zdrojů, 50 příkladů u 20 opatření. Měřeného málo: Taucha (Sasko) ✅ průlehy po 25-30 letech funkční, selhává údržba; náklady 35-45 €/m² napojené plochy, provoz 1-2 €/m²/rok vs. 20 €/m²/rok kanalizace; Werther ✅⏳ na hlíně (HSP D) rýhy v zimě plné -> pro Koryčany regulovaný odtok; Stockholm ✅⏳ 2 000 rabátek; Graz MUFUWU ✅ retence nevyčíslena. U03 dostal cenovou položku v EUR.
- **Sjednocení kvantifikačních MD**, 22. 10. (rozhodnutí uživatele): `tools/build_katalog_md.py` generuje do KATALOG-Z-S/U-P/L-LES-T-C.md sekci „Doplnění z rešerše dobré praxe“ z JSON (13 + 11 + 7 bloků); přepisuje se celá, ručně needitovat. Další krok: **UX zobrazení opatření** (zjednodušený výběr na pozemku, podrobnosti až na zájem) - zadání připravit.
- **Blok D (krajina)**, 22. 10.: katalog **v0.6 / JSON 0.8**, bez nových ID; 157 zdrojů, 57 příkladů u 26 opatření. Měřené: Sedmihorské mokřady ✅ +11 543 m³ na 6 ha po odstranění drenáží (T02); MENDELU ✅⏳ vsak pastvina 7 / louka 12,6 / neobhospodařovaný 34,5 mm/min (L02); leaky dams model ✅ 1. řád -50 % špičky, 3. řád +10 % v 22 % epizod -> jen do potůčků v Chřibech (T03); Pickering ✅⏳ jen model; Kyjovka u Moravské Nové Vsi ✅ 1 730 m nového koryta (T04); FVA BW rigole v lesní cestě ✅ (LES02); Kypr terasy -87 až -98 % eroze ✅⏳ (C03). **Rešerše uzavřena.**
- Dohledávky: kanalizace Koryčany = jednotná s odlehčovacími komorami (Plán povodí Dyje 2009 ✅⏳, DY100033), stav po rekonstrukci ČOV neověřen; podíl WC na spotřebě - primární český zdroj nedohledán, zůstává 🤔 20-30 %.
- `tools/stahni_zdroje.py` + `.bat`: archiv fotek a PDF k rešerši do `..\zdroje-archiv\` (mimo git; z Claude stažení neprojde kvůli síti, spouští uživatel na PC).

### Rozhodnutí (relace 12)
- 21. 10. 2026 - **Blok B první** (uživatel): aplikace cílí hlavně na pozemek a dům. Nebránit se nápadům ze středomoří a oblastí adaptovaných na nedostatek vody, pokud dávají smysl na jižní Moravě s klimatickou změnou.
- 21. 10. 2026 - **Příklady dobré praxe v aplikaci ANO** („Kde to funguje“); styl podrobného popisu s odkazy z KATALOG-RESERSE.md se přejímá i pro web.
- 21. 10. 2026 - **Olla (Z12) schválena**; podklady archivovat (fotopostup Záhrada.sk) pro případ ztráty zdroje - skript pro PC, fotky mimo git (autorská práva).
- 21. 10. 2026 - **S06 dešťová voda na WC jako samostatné opatření** (uživatel): dvojité rozvody a úspora pitné vody, odlišit od šedé vody (S05).
- 21. 10. 2026 - **Kategorie H (organizační opatření při vedrech) ANO** (uživatel).
- 21. 10. 2026 - **U08 mlžení jen pro letní hromadné akce**, ne jako trvalý prvek - jinak nemá smysl (uživatel).
- 21. 10. 2026 - Z06 aktualizovat podle CzechGlobe (uživatel).
- 22. 10. 2026 - U09 a doplňky bloku C schváleny bez změn (uživatel).
- 22. 10. 2026 - Blok D schválen; uživatel doplnil terénní znalost: 3 tůně v nivě Kyjovky u Bohuslavic u Kyjova vedle cyklostezky (online nedohledáno, zapsáno jako citace 🤔).
- 21. 10. 2026 - Olla: stačí odkaz na Záhrada.sk + místní záloha pro uživatele; S06 bez dalších vstupů (počet osob napevno 4).

### Další kroky
1. Uživatel: spustit `tools\stahni_zdroje.bat` (archiv podkladů), zkusit karty „Kde to funguje“ na telefonu.
2. ~~Bloky A, C, D~~ hotovo 22. 10. Rešerše uzavřena. Pro D připraveno: suché kamenné terasy Kypr EGU 2017 ✅ (C03); **Adapterra 2023 zvl. ocenění „Obnova údolní nivy řeky Kyjovky“** ✅ - dohledat lokalitu a realizátora (T02/T04).
3. Po všech blocích: KATALOG-Z-S.md, KATALOG-U-P.md, KATALOG-L-LES-T-C.md doplnit o nové položky (zatím jen KATALOG.md a JSON), `vahy_skaly`.
4. Znovu zkusit neotevřené zdroje: Salzburg Regenwassermanagement (robots), Natur im Garten NÖ (web offline 21. 10.), derStandard MA48 fasáda (paywall), HAL (bot-wall).

### Na co ses nezeptal (relace 12)
- (celek) `overeno_dne` u zdrojů = datum buildu (DNES), ne skutečný den otevření; u bloků B/A je to 21. 10., u C/D 22. 10. - stačí, nebo chceš skutečná data po zdrojích?
- (blok D) Tůně u Bohuslavic: máš fotku nebo rok? Dal bych je do příkladu T02 s tvým jménem jako zdrojem pozorování.
- (blok D) Meliorace v nivě Stříbrníku: žádost na SPÚ (N02) je stále otevřená - bez ní nelze T02 u nás naplánovat.
- (blok A) H01 předpokládá pečovatelskou službu a rozhlas v Koryčanech - existují? Kdo by plán vedra na úřadě držel?
- (blok A) Pítko na náměstí: je tam přípojka vody? Cena a správce (VaK Kroměříž) nedohledány.
- (blok A) Metodika a mapy CzechGlobe/UPOL pro města nejsou veřejně dohledatelné - chceš, abych napsal dotaz na UPOL (M. Lehnert) o podklady pro malé město?
- Má se u S06 v aplikaci počítat s počtem osob v domácnosti (vstup v průvodci Můj pozemek)? Teď je napevno 4 osoby 🤔.
- Kanalizace Koryčany (jednotná/oddílná) stále neověřena - pro S02, S06 a odlehčení kanalizace je to klíčová otázka na město.
- Chceš do katalogu i „zimování“ a údržbu (olla, filtr šedé vody) jako samostatný text, nebo stačí v rizicích?
- Zahrada.sk je slovenský komerční magazín (Jaga): stačí odkaz a vlastní popis, nebo chceš požádat o souhlas s použitím fotek v aplikaci? Teď fotky jen v soukromém archivu.
- Čísla spotřeby (WC 20-30 %) jsou z letáku bez zdroje a z polského výpočtu; primární zdroj SOVAK/ČSÚ chybí - chceš, abych napsal dotaz na VaK Kroměříž (skutečná spotřeba Koryčany)?

### Předpoklady (relace 12)
- (blok D) Adapterra 2023 „Obnova údolní nivy Kyjovky“ = buď Moravská Nová Ves (Povodí Moravy), nebo Bohuslavice (tůně) - nerozhodnuto, obojí uvedeno.
- (blok D) Přepočet 11 543 m³ / 6 ha ≈ 1 900 m³/ha je můj, ne z článku; platí pro niveau nivy s drenážemi, ne pro suché svahy.
- (blok C/D) Ceny v EUR (Taucha) ponechány v EUR s rokem; nepřepočítávám na Kč.
- (blok A) „Pocitová teplota“ z tiskové zprávy TAČR brána jako index typu PET, ve zdroji není výslovně pojmenován.
- (blok A) H01 nese kontext=True (opatření samosprávy); účinek CH jen slovně, do součtů nevstupuje.
- Klimatická podobnost: Bavorsko (Veitshöchheim, Würzburg), Sasko, Braniborsko, Dolní Rakousko, jižní Polsko ~ Koryčany; Austrálie (Fremantle) a Arizona jen pro mechanismus (šedá voda, olla), čísla označena jako nepřenositelná.
- Úspora WC v S06 odvozena 🤔 z 86,7 l/os/den (ČSÚ 2023) × 20-30 %; nádrž 5 m³ a 4 osoby jako výchozí domácnost.
- Příklady bez měření (Ořechov, Kyselov, Roeschwoog) jsou v aplikaci označené „Bez měření“; do součtů nevstupují.
- Doplňky v `build_opatreni.py` nemění původní kvantifikace, jen přidávají; pořadí kvantifikací = původní, pak nové.
- Dvě kvantifikace Z12 (📄 60-70 % a 📄 50-70 %) se v aplikaci zobrazují obě se značkou citace; v součtech vody se W nepočítá.

## Opatření - UX výběru (relace 12, 22. 10. 2026)

### Hotovo
- Zadání `docs/OPATRENI-UX-ZADANI.md`; rozhodnutí uživatele: výběr občanem podle oblastí, zjednodušená karta, katalog bez technických štítků, čtvrtá oblast **Život a voda v krajině** (chce), vzorový příklad v katalogu, Krajina v hlavním výběru.
- Aplikace (`build_dummy.py`): **Katalog** = dlaždice KDE (Zahrada / Dům a střecha / Obec a škola / Krajina / Měř s námi) + přepínače CO ŘEŠÍM (Sucho / Příval a voda do kanálu / Horko / Život a voda v krajině); staré filtry pod „Podrobné filtry (pro školu a úřad)“. Karta: název + pracnost slovy + jedna věta (`popis`) + **jedno číslo** (`jednoCislo()`: z EFF pro vzorový pozemek 100 m² střechy / 50 m² dvora / 250 m² zahrady / HSP B / 10 mm, jinak první doložená hodnota pro zvolenou oblast, jinak „bez čísla“) + „+ život a pestrost“ u B; podrobnosti (Kde to funguje, zdroje, cena, povolení, financování) rozbalovací. Řazení: pracnost, pak kontextová.
- **Můj pozemek**, krok 4: stejné přepínače CO ŘEŠÍM filtrují karty (`PZCO`); hlavička karty zjednodušena (chipy cena/povolení přesunuty do rozbalení).
- Mapování oblastí z účinků (`CO`): sucho = I, R, W, E; příval = Q, R, I, ER; horko = CH, E; život = B + vše s místem T/L/LES. Mapování KDE z místa (`KDE`). Vše v `build_dummy.py`, JSON beze změny.
- `popis` doplněn u 48 opatření (teď 66/66).
- Hlavička: verze katalogu z `meta.verze`.
- **Oprava podle zpětné vazby 22. 10. 09:15** (uživatel): automatické „jedno číslo“ z kvantifikací nestačilo („17-79 %“ bez slovesa, „ochlazení o 2 400 úmrtí“). Nově pole **`hlavni_cislo`** v JSON (v0.9) - ručně napsaná věta pro všech 66 opatření („výpar z půdy nižší o 17-79 %“, „ve stínu stromu o 8-11 °C chladněji“); spočtené číslo z jádra má přednost jen když vyjde víc než nula (nikdy „0 m³“). Pracnost = tečky ●○○ / ●●○ / ●●● s legendou místo slov; ID opatření schováno do podrobností; čísla bez zbytečných desetin.
- Kontrola Chromium 1280/375 px bez chyb; test VŠE OK.

### Na co ses nezeptal (UX)
- Věty v `hlavni_cislo` jsem napsal sám z kvantifikací; projdi je v katalogu, které chceš přeformulovat (je to jeden slovník v build_opatreni.py).
- Oblast „Život“ zahrnuje automaticky všechna T/L/LES opatření - souhlasíš, nebo jen ta s účinkem B?
- Krok 4 na pozemku má řazení „nejvíc vody za nejmíň práce“ i při filtru Horko - tam by dávalo smysl řadit podle CH. Zatím ne.

### Předpoklady (UX)
- Vzorový pozemek: 100 m² střechy, 50 m² dvora (dlažba s pískovými spárami), 250 m² zahrady, HSP B, sklon 3 %, svody do kanálu, déšť 10 mm.
- „Jedno číslo“ upřednostňuje spočtené EFF před katalogovou hodnotou; odhady (🤔) se jako hlavní číslo nezobrazují.

## Zdroje dobré praxe 4. 11. 2026

- Uživatel přinesl článek iRozhlasu o revitalizaci Otročínského potoka (Povodí Ohře, 2. etapa, 531 m, meandry, tůně, mrtvá ramena, 1,82 mil. Kč bez DPH podle Registru smluv) - chce něco takového udělat u Koryčan.
- Zapsáno jako příklad k **T04** (`build_opatreni.py` -> `opatreni.json`, `KATALOG-L-LES-T-C.md`, `KATALOG-RESERSE.md`); aplikace ho ukazuje v kartě T04 v bloku „Kde to funguje“.
- Fotka (Povodí Ohře, autorská) jen do archivu na PC: `tools/stahni_zdroje.bat` -> `..\zdroje-archiv\T04_otrocinsky_potok_2026\`. Z Claude se stáhnout nedá (síť), do veřejného repozitáře nepatří.
- Druhý příklad téhož dne: **Jizbický les, Stupnický potok** (Lesy ČR, zahrazené lesní meliorační kanály, tok vrácen do původního koryta, 30 ha, iROZHLAS 14. 10. 2026) -> příklad k **T02**; fotky (3, ČRo) do `..\zdroje-archiv\T02_jizbicky_les_2026\`. Pro Koryčany: ověřit, zda jsou v lesích nad nádrží meliorační kanály (Lesy ČR, Státní pozemkový úřad).
- Další krok, pokud to chce rozjet: zjistit opevněné a napřímené úseky Stříbrníku a Kyjovky v území (terén + ortofoto), oslovit Povodí Moravy; projekty revitalizace dělá správce toku.

## Půdy VÚMOP v modelu (27. 10. 2026)

- VÚMOP poslal 27. 10. 2026 na žádost z 19. 10. vektor hydrologických skupin půd **HSP 2026** (GPKG, vrstva HSP_2026, atribut HSP, EPSG:5514, obec + 500 m, 1 352 polygonů: A 65, B 895, C 295, D 87, B/D 2, bez hodnoty 8). Licence **CC BY-NC**: nekomerční použití, úpravy a prezentace povoleny, uvádět „VÚMOP, v.v.i.“. Podle VÚMOP letos celorepubliková aktualizace mimo ZPF, lesy podrobněji v HSP.
- Soubor uložen na PC do `data\vumop\HSP_Korycany.gpkg` (gitignore *.gpkg - do veřejného repozitáře nejde). Kontakty z e-mailu se nikam nezapisují.
- `tools/05_hsp.py` čte GPKG bez GDAL (sqlite3 + WKB) a když soubor existuje, použije ho sám (`--bez-vumop` = stará cesta). Pořadí: VÚMOP > BPEJ (Janeček tab. 2.2) > nejbližší hodnota. B/D = D (neodvodněno, odvodnění neznáme). `09_balicek_web.py`: licence pásem hsp a cn CC BY-NC.
- Přepočet 05 -> 06 -> 09 udělal Claude v kontejneru nad rastry z PC (kontrola: stará cesta dala buňku po buňce totéž co PC). Změnila se jen pásma hsp, hsp_zdroj, cn (+ rastr.json, hsp_info.json, cn_info.json, náhledy). Testy jádra 37/37 OK.
- Výsledek v území modelu: HSP A 11 %, B 68 %, C 11 %, D 10 % (dřív A 1, B 61, C 12, D 27 %); odhad 1,2 % (dřív 38,5 %). CN vážené 67,4 (dřív 72,5); Kyjovka 68,1 (75,9), Stříbrník 60,1 (65,2), Lískovec 78,0 (79,0), Blišice 64,2 (70,5). Odtok P40 74 tis. m³ (dřív 99 tis.), P60 195 tis. (253 tis.). Celé území kap. 3 při lijáku 32 mm: 64 069 m³ (dřív 82 340).
- Hlavní příčina: lesy (40 % území) mají podle VÚMOP skoro všude skupinu B, odhad z nejbližší BPEJ jim dával často D. Na orné půdě se VÚMOP s BPEJ shoduje v 63 % buněk, VÚMOP má víc skupiny A.
- Texty aplikace (Můj pozemek, Celé území, O modelu, banner) a stav.html přepsány na VÚMOP; VRSTVY.md a JADRO.md doplněny.
- Nové rastry (data\dmr\hsp.tif, hsp_zdroj.tif, hpj.tif, cn.tif, odtok_P20/40/60.tif) a GPKG zapsal Claude rovnou na PC, takže PC i web jsou ve shodě; `vyrob_cn.bat` není potřeba spouštět (kdyby se spustil, dá díky GPKG stejný výsledek).

## Relace 25. 10. 2026 - shrnutí

Hotovo dnes: Jak bylo zeštíhlené podle náčrtu; Můj pozemek, Celé území, Katalog a O modelu sladěné se stylem Jak bylo (podrobnosti v sekcích níže); kódy opatření v textech nahrazeny slovy; oprava LES03 (les a voda) a filtru „Měř s námi“; dotace s odkazem a větou kdy-kolik-na co (ověřeno 25. 10.); stav.html aktualizován (stav k 25. 10., katalog 66 opatření a 157 zdrojů, dotace, Jak bylo s čísly roku 2026 do 23. 10., aplikace 5 záložek, další kroky, zdroje; opraveno „vlastní čidlo“ -> čidlo hlásné služby a „48 %“ -> 38 % odhadu HSP).

### Další kroky (pořadí)
1. Zkouška celé aplikace s dalšími lidmi (Můj pozemek kroky 1 a 4, Celé území kapitola 3), sbírat, kde se ztrácí.
2. AOPK OPŽP ZMV 17. výzva končí 3. 11. 2026 - rozhodnutí obce nebo oddílu, jestli něco podat (tůň, výsadba).
3. Validace: žádost Povodí Moravy (srážkoměr a průtok u přehrady); porovnat odtok modelu s epizodami u Kachníku.
4. VÚMOP: odpověď na žádost o HSP (odeslána 19. 10.) - pak přepočet CN.
5. Lokální čísla ClimRisk pro k. ú. Koryčany (čeká na uživatele) a místní fotky se souhlasem.
6. Podmínky užití otevřených dat ČHMÚ zapsat do VRSTVY.md.

### Na co ses nezeptal a měl bys (25. 10.)
- ~~Výchozí déšť v Celém území 10 mm~~ rozhodnuto 25. 10. večer: výchozí je liják 32 mm (jednou za 2 roky) pro celou stránku i hráz; Můj pozemek dál začíná na 10 mm.
- Karty velkých projektů v Celém území (kapitola 5) a dlaždice v katalogu se ještě mírně liší.
- Nadace Partnerství „Pro odolná města a zdravou krajinu“ (obce, 50-200 tis. Kč, uzávěrka letos 15. 10.) - oficiální stránku neotevřena, nezařazeno.
- Katalog na mobilu má i po zkrácení 10 500 px; filtry jsou nahoře, ale skupiny by šly i sbalit.

### Předpoklady zvolené 25. 10.
- Texty hlaviček kroků, kapitol a karet psal Claude; náčrtky k opatřením mimo zahradu přiřadil Claude (některé se opakují).
- Rozdělení Hotovo / Rozpracováno / Chybí v O modelu sestaveno ze STAV.md.
- NZÚ: odkaz na závazné pokyny SFŽP (PDF), čísla ověřena přes ceskestavby.cz (oficiální web NZÚ se nenačetl).

## O modelu - aktuální stav a dotace (25. 10. 2026)

Podnět uživatele: aktualizovat O modelu podle skutečného stavu a sjednotit styl; dotace odkazem na konkrétní příležitost s jednou větou KDY, KOLIK, NA CO; vlastní prostředky = bez byrokracie; participativní rozpočet Koryčan odkazem na web města (neopisovat, znění se mění).
- O modelu přestavěno na 5 kapitol s rozcestníkem: 1 Co je hotové a co chybí (3 sloupce Hotovo / Rozpracováno / Chybí, „nevalidováno“), 2 Jak se počítá (metody po záložkách, vysvětlení značek, konstanty sbalené), 3 Odkud jsou data (tabulka zdroj, licence, k čemu), 4 Z čeho to zaplatit (karty programů), 5 Co model neumí + kdo za tím stojí (odkaz GitHub a stav.html).
- Programy (tools/build_opatreni.py, PROGRAMY): nová pole `kratce`, `url`, `veta` (KDY, KOLIK, NA CO), `overeno`, u agrolesnictví `stav_text`; stav `prubezne` (NZÚ) a `mesto` (participativní rozpočet). Stav karty a „otevřeno do“ se počítá z data v prohlížeči, takže výzva se po termínu sama ukáže jako zavřená. Filtr katalogu „jen s dotací, která je teď otevřená“ taky podle data.
- Ověřeno online 25. 10. 2026 ✅: participativní rozpočet Koryčany existuje (korycany.cz, stránka s výzvou na rok 2026 a zásadami; hlasování přes Mobilní rozhlas „Dáme na vás“); AOPK OPŽP ZMV 17. výzva 20. 10. - 3. 11. 2026, 275 mil. Kč, žadatelé vč. fyzických osob a NNO; OPŽP 105. výzva 17. 6. - 17. 12. 2026, 70/85 %, 200 mil. Kč, ne fyzické osoby; OPŽP 104. výzva skončila 25. 9. 2026; PPK B 2/2026 skončila 18. 6. 2026, max. 250 000 Kč, B.3 jen mimo zastavěné území, o 2027 nic; agrolesnictví: ohlášení zájmu do 15. 5. 2026, žádost do 30. 11. 2026; NZÚ RD: zvýhodněný úvěr do 100 000 Kč na dešťovou vodu pro WC a zálivku (150 000 Kč se šedou vodou), zelená střecha 2 000 Kč/m², jen s energetickým opatřením (ceskestavby.cz, aktualizováno 15. 10. 2026; oficiální stránka novazelenausporam.cz se nenačetla).
- „Z čeho zaplatit“ v katalogu a v Celé území: vlastní peníze „(bez byrokracie)“, ostatní programy jako odkaz s krátkým názvem a stavem. POPFK (ukončen) se nezobrazuje.
- Nalezeno navíc, nezařazeno: Nadace Partnerství „Pro odolná města a zdravou krajinu 2026“ (obce, 50-200 tis. Kč, uzávěrka 15. 10. 2026) - jen z přehledu BMO, oficiální stránku jsem neotevřel.

## Katalog - náčrtky a sladění stylu (25. 10. 2026)

Podnět uživatele: doplnit do katalogu náčrtky opatření z Můj pozemek a sladit stránku s ostatními (přehlednost, pochopitelnost).
- Úvod ve stylu Jak bylo („Co se dá udělat“), filtry v boxu (Kde, S čím to pomůže, počet a „Zrušit výběr“), podrobné filtry s popisky bez kódů.
- Karty jako dlaždice v kroku 4 Můj pozemek: náčrtek, krátký název + podnázev ze závorky, popis, hlavní číslo, štítky (pracnost slovy, cena od, kdo rozhoduje, povolení, + život, velký projekt), „Kde to funguje“, „Proč a jak“ (účinky se zdroji, cena, z čeho zaplatit, povolení, kde a kdo, „Nejdřív je potřeba“ a „Hodí se k“ slovy). Kód opatření jen drobně na konci „Proč a jak“. U zahradních opatření odkaz „Spočítej u sebe“.
- Náčrtky: 19 ze zahrady a domu převzato z Můj pozemek (AKCE), pro ostatní dokresleno 17 nových ve stejném stylu (pás po vrstevnici, větrolam, cesta s příkopem, pramen, přehrážka, potok, les, nádrž s hrází, srážkoměr, studna, teploměr, stínění, plán, mlžení, rýhy, vlhkoměr, drenáž); mapování KAT_IK v build_dummy.py.
- Skupiny podle hlavního místa (Na zahradě, Na domě a střeše, V obci a ve škole, Na poli, Na louce a pastvině, V lese, U potoka..., U cest..., Měř s námi) s rozcestníkem nahoře; bez filtru je ve skupině vidět prvních 6 (mobil 3) nejsnazších, zbytek „Ukázat další“. Stránka 7 000 px na počítači (dřív 11 000), 10 500 px na mobilu (dřív 18 000).
- Opravena chyba: filtr „Měř s námi“ nenašel nic (měření nemají místo M); kdeOp bere i předponu kódu.
- Katalog (build_opatreni.py): popisy měření M01-M06 přepsány do běžné řeči (dřív „validace, argumentace“, „ukázka účinku CH“). Prázdná cena se ukazuje jen jako „Cena: neověřena“.
Ověřeno headless: počítač a mobil, světlý i tmavý režim, filtry a „Zrušit výběr“, bez kódů v textu karet (zbývá jen norma SPPK C02 003), ostatní záložky bez chyb.

## Celé území - kapitoly ve stylu Jak bylo (25. 10. 2026)

Podnět uživatele: čtenář nechápe CN, stránka míchá témata bez rozdělení, opatření se odkazují jen kódem (S02, P04...).
- Úvod (nadpis „Kdo v Koryčanech rozhoduje o vodě“) + obsah s 5 kapitolami (odkazy): 1 Domácnosti, 2 Velké střechy, 3 Pole, louky a les, 4 Hráz na potoce, 5 Velké projekty. Na konci výzva „Začni u sebe“.
- Jeden výběr deště pro celou stránku (lepivý pruh nahoře: běžný 10, silný 20, liják 32, vzácný 53, extrémní 87 mm); select „Jiný déšť“ (26 a 94 mm) je v Upřesnit čísla kapitoly 1. Hráz bere déšť odtud (h-rain skrytý, synchronizovaný).
- Každá kapitola: nadpísek, nadpis, věta se zjištěním (počítaná), box „Zkus si to“, klíčová čísla jako v Jak bylo, podrobnosti a metodika ve sbaleném rámečku „+“.
- Kap. 1: tlačítka opatření s ikonami a slovy (odpojit okap od kanálu, dešťový záhon, sud nebo nádrž 1 m³, propustná dlažba); boxy „Na co to nestačí“ a „Co to ale je“ zkrácené; rozpad po částech území s čitelnými názvy.
- Kap. 2: sloupcový graf vody ze střech podle účelu, karty „Kdo s tím může co udělat“ (domácnosti, firmy, obec, zemědělci, bytové domy) slovy; tabulka sbalená.
- Kap. 3: vysvětlení „číslo odtoku (CN)“ se stupnicí 50-100 (les, louky, zahrady, orná, střechy a silnice) a větou, do jakého deště se vsákne všechno (Ia = 0,2 S). Posuvníky slovy bez kódů, zaškrtávátko opravené. Nápověda „Přepnout na liják“, když se na polích při slabém dešti nic neděje. Klíčová čísla: odtok teď / se změnami / eroze t/ha proti přípustným 9 t/ha.
- Kap. 4: mapa v zaobleném rámečku, bobr jako box, podmínky stavby sbalené.
- Kap. 5: karty velkých projektů: popis, „Co to udělá“, kdo rozhoduje, povolení; důkazy a financování sbalené. Kódy zmizely.
- Katalog (tools/build_opatreni.py): 24 odkazů kódem v textech přepsáno slovy (např. „dešťovou z S01“ -> „ze sudu nebo nádrže“). Zůstal jen kód normy „SPPK C02 003“ (není opatření).
- Oprava věcné chyby v katalogu: LES03 (druhově pestrý les) tvrdil „zadrží víc vody než smrk“ a hlavní číslo „listnatý les propustí o 15 % víc vody“, citovaná data (Liz, AV ČR) říkají opak: v suchých letech propouští víc smrk, průměrně bez rozdílu. Nově: přínos je odolnost porostu (kůrovec, vítr), vody v půdě průměrně stejně. T07: „(počítá jádro)“ -> odkaz na kapitolu Hráz na potoce.
Ověřeno headless: počítač a mobil, světlý i tmavý režim, bez chyb JS, bez vodorovného posunu; odkaz z Můj pozemek (krok 5) přenese déšť i „jako můj pozemek“.

## Můj pozemek - sladění stylu s Jak bylo (25. 10. 2026)

Podnět uživatele: sladit vzhled s Jak bylo (aspoň zaoblené rohy rámečku mapy), přehlednost a orientace návštěvníka.
- Společná hlavička nad mapou i panelem: „Krok N z 5“, nadpis a jedna věta, co v kroku udělat (texty v PZ_HEAD, krok 1 se mění po výběru parcely). Nadpisy h2 uvnitř kroků zrušené.
- Mapa v rámečku s rohy 14 px; „Z map víme“, výsledky deště, posledních 30 dní, ukazatel Oázy a „Kolik vody odteče“ jako boxy jako v Jak bylo (rámeček, 14 px, nadpísek).
- Ukazatel kroků: čísla v kroužcích, hotové kroky vybarvené; na mobilu jen název aktuálního kroku.
- Krok 1: box „Jak to půjde“ (3 kroky), první číslo v boxu; pruh „Najdi svůj dům“ nahradila hlavička. Na mobilu hledání na celou šířku, tlačítka pod ním.
- Krok 2: otázky číslované 1-3, „Upřesnit čísla“ až za nimi.
- Krok 5: box „Kolik vody odteče při dešti X mm“, řádky „teď“ a „s tvými opatřeními“.
- Výpis výběru bez dvojitých závorek („parcela č. 1858 (87 m², 1 budova)“). Opraveno prázdné okno našeptávače (čára pod hledáním).
- Na mobilu se „Z map víme“ ukazuje jen v kroku 2 (kratší posun ke hlavnímu obsahu).
Ověřeno headless: počítač 1300 px a mobil 390 px, světlý i tmavý režim, kroky 1-5, bez chyb JS a bez vodorovného posunu.

## Jak bylo - zeštíhlení první stránky (25. 10. 2026)

Podnět uživatele: náčrt působil stručněji a údernějí než živý web. Vlastní rozbor (měřeno headless): živá stránka měla 7 300 px na počítači a 11 600 px na mobilu, výzva „Co s tím u vás doma“ až na 10 800 px (mobil); pod každým grafem dlouhá šedá poznámka (celkem ~1 700 znaků, opakovala text kapitol), legendy vyšší než graf (mobil), 18 dlaždic s čísly, detail období (nástroj, ne příběh) uprostřed příběhu, letošek zahrabaný.
Klíčové pro první stránku: titulek a 3 čísla; v každé kapitole jedna věta se zjištěním + graf s popisky přímo v grafu (rekordní rok, letošek) + krátká legenda a jednořádkový zdroj; ilustrace a schémata (vysvětlení žízně); 5 největších lijáků; letošek 4 karty; výhled 3 věty; výzva.
Přesunuto do sbaleného „Více o tématu“ (dole): výběr období a srovnání ročníků (celý detail), karty trendů (výpar, bilance, 5 karet horka), měsíční bilance + fakta za ČR + zdroje, dlouhé poznámky ke grafům, Jak to číst, zdroje. Z hlavního grafu horka vypuštěny tropické noci (zůstávají v kartě a popiscích) a nulové supertropické dny. Výsledek: 4 600 px počítač, 6 700 px mobil, výzva na 6 100 px (mobil).

## Jak bylo - datový příběh v produkci (22. 10. 2026 večer)

Podle schváleného náčrtu (artefakt „Jak bylo jako datový příběh - náčrt“). `build_dummy.py`, záložka Jak bylo:
- Titulek „Prší pořád stejně. Krajina přesto vysychá.“, perex, 3 klíčová čísla (normál srážek a 1921-1950, možný výpar a trend, tropické dny 2001-2010 proti posledním 10 rokům) - vše počítané z dat (`JB.p1`, `JB.p2` z grafů, `N.rok`, `N.mesic`).
- Kapitoly: 1. Kolik u nás naprší (graf srážek od 1921) + box Kam mizí déšť (ilustrace koloběhu); 2. Krajina má větší žízeň (graf srážky minus výpar) + box Kde se ten rozdíl vezme? (3 schémata zima / jaro-léto / konec léta, měsíční graf bilance z normálů, 3 fakta ČR se zdroji FAO-56, VTEI 2022/5, NKS 2020); 3. Horka přibývá (graf horka + karty); 4. Když přijde liják (5 největších denních srážek, jen měření - `top_denni` v `13_normaly_pocasi.py`); 5. Letošek (4 karty) + dosavadní detail období; Co nás čeká (CzechGlobe klimatickazmena.cz ✅: do pol. století +2 °C (1,8-2,5), léto +2,5 °C, srážky +3,6 % (-5 až +9 %), zima víc, léto méně; IPCC AR6 ✅⏳); 6. Co s tím u vás doma (výzva + ilustrace domu se 4 opatřeními, odkazy na Můj pozemek a Katalog); Jak to číst sbalené.
- Ilustrace jsou vlastní SVG s barvami z proměnných (světlý i tmavý režim, nové `--soilbg`, `--water-l`). Fotky zatím nejsou (místa pro ně v náčrtu: nádrž/Kyjovka v suchu, skauti měří IR teploměrem, povodeň 12. 6. 2012) - až budou fotky se souhlasem, doplnit.
- Lokální výhled pro katastr Koryčan: ClimRisk (climrisk.cz) má data po katastrech, ale jen v mapovém rozhraní - čísla pro Koryčany (tropické dny, srážky 2021-2050 ...) může uživatel odečíst a poslat, Claude je doplní do boxu Co nás čeká.

## Můj pozemek - krok 4 jako hra (22. 10. 2026 odpoledne)

Podnět: test s občanem - opatření nebyla jasná ani vidět (jen 3 karty, žádný obrázek, po výběru z „Další možnosti“ se seznam sbalil). Uživatel chce gamifikovat, zviditelnit CO a PROČ, navázat na skutečný déšť za 30 dní.

### Hotovo
- Krok 4: **všechna vhodná opatření viditelná jako dlaždice** ve dvou skupinách („Zadrží vodu z deště“, „Proti suchu, horku a pro život“), bez sbalování. Dlaždice = vlastní piktogram (SVG, 19 kusů, `IK`), krátké CO jako úkol (`AKCE`, např. „Dej pod okap sud nebo nádrž“), PROČ jednou větou (spočtené m³ + konve 10 l, jinak `hlavni_cislo`), štítky pracnost slovy / cena od / +m³. Klepnutí kamkoli = výběr (zaškrtávací kolečko). „Proč a jak“ = původní text, kde to funguje, zdroje; otevřené zůstanou otevřené i po přepočtu.
- **Ukazatel „Tvůj pozemek je“**: % deště, které zůstane doma při zvoleném dešti, úrovně Kapka (0) / Louže (25) / Tůňka (50) / Oáza (80 %; původně Houba, uživatel 22. 10. chtěl jiné slovo), tip „Do další úrovně: zkus X (+m³)“ (nejvíc vody za práci), odznaky „Pomáháš proti: přívalu, suchu, horku, pro život“. Mini ukazatel v dolní liště kroku 4.
- Výběr začíná prázdný (dřív předvybráno S02 + Z01). Při výběru se automaticky přidá, co je potřeba (sud -> odpoj okap), s hláškou.
- **Skutečný déšť za posledních 30 dní** (`posl30`, data `D.pocasi` jako Jak bylo, každý den ≥ 1 mm počítán zvlášť): krok 3 blok „Skutečně u tebe“ (mm, dny, odteklo m³, ze střechy do kanálu, konve), krok 4 v ukazateli, krok 5 ve výsledku. Nádrž se mezi dešti počítá jako prázdná 🤔.
- Kontrola: headless Chromium 1300 / 390 px, světlý i tmavý, výběr, zachování otevřených podrobností, odkaz se stavem, ostatní záložky bez chyb; `node web/test_jadro.js` VŠE OK.

- **Úprava 22. 10. večer (uživatel):** jednotky - vany zrušeny; pod 1 m³ konve (10 l), od 1 m³ jen m³. Pozemek bez zahrady (zeleň < 10 m²): zahradní opatření (záhon, vsak, strom, mulč, louka, olla...) jdou do „Nehodí se“ s důvodem, nahoře pobídka „Patří k domu i zahrada? Označ ji v mapě“ (i v kroku 1). Nejvyšší úroveň **Oáza** místo Houba.
- **Rozhodnutí 22. 10. (uživatel):** stránku pojmout jako datový příběh (datažurnalistika: střídání krátkého textu, boxů, grafů reálných čísel a střízlivé grafiky). Obrázky = kombinace: místní fotky (obec, nádrž, povodeň 2012) se souhlasem autorů + SVG ilustrace opatření a principů v jednotném stylu (Claude), Wikimedia Commons jen na mezery. Postup: nejdřív klikací náčrt záložky Jak bylo jako příběh, pak rozhodnutí a přestavba. **Náčrt hotový (22. 10.)**: artefakt „Jak bylo jako datový příběh - náčrt“ na claude.ai (https://claude.ai/artifact/EL38VfPoUngqQzbDimGVsE) - 6 kapitol (kolik naprší, kam mizí déšť, krajině chybí voda, horko, liják, letošek, co s tím), grafy z reálných dat, 3 místa pro místní fotky (nádrž/Kyjovka v suchu, skauti měří IR teploměrem, povodeň 12. 6. 2012), 2 vlastní SVG ilustrace (koloběh: 633 mm srážek vs 858 mm možného výparu; dům se 4 opatřeními). Připomínky 22. 10. večer: jednoduchá schémata se líbí (styl držet); písmo nadpisů Fraunces vadilo (zvláštní s a j) -> **Source Serif 4** v náčrtu i v aplikaci; doplněno vysvětlení deficitu „Kde se ten rozdíl vezme?“ (možný výpar = žízeň, skutečný výpar nemůže být větší než déšť, při vyčerpání půdy klesá k nule - FAO-56; zima doplní ~95 mm, březen-září chybí ~320 mm - měsíční graf z normálů; ČR 1981-2019: 675 mm srážek = ~505 mm výpar + 170 mm odtok, z toho 72 mm doplnění podzemní vody, při +0,4 °C o 7-12 % méně doplnění - Kašpárek a kol. VTEI 2022/5; deficit se přenáší mezi roky od 2015 - Národní koalice pro boj se suchem 2020). Stejné vysvětlení zkráceně v „Jak to číst“ v aplikaci. **Zvětšení grafů (22. 10. večer, uživatel):** u každého grafu v Jak bylo tlačítko „Zvětšit“ (i klik na graf) -> okno (`<dialog>`) s kopií aktuálního grafu, nadpisem a legendou; na telefonu graf min. 860 px šířky s posouváním do stran, začíná u nejnovějších let; zavírá křížek, Esc nebo klik mimo.

### Na co ses nezeptal (krok 4)
- U parcely jen s domem (bez zahrady) se nabízí i zahradní opatření (louka, mulč, olla). Mám je při nulové zeleni přesunout do „Nehodí se“ s nápovědou „klepni i na zahradu“?
- Vsakovací box sám dá u malého domu hned 100 % (Oáza). Fyzikálně správně, ale hra je pak za jedno klepnutí. Chceš úrovně počítat i z ročního zadržení nebo z odznaků?
- Společné počítadlo za obec (sociální srovnání) zatím ne - potřebuje ukládání mimo GitHub Pages.

## Můj pozemek - průvodce (relace 11, 21. 10. 2026)

Zadání: `docs/POZEMEK-UX-ZADANI.md`. Výsledek: záložka Můj pozemek je průvodce po krocích 1-5 (varianta A). Odkaz pro leták nebo QR kód rovnou do záložky: https://skauti-korycany.github.io/korycany-voda/#pozemek

### Hotovo
- **UX rozbor** živé verze (1300 a 390 px, světlý i tmavý): výsledek (Krok 5) až 3 300 px (desktop) / 6 000 px (mobil) od začátku, mezi tím 13 karet; výchozí smyšlená čísla před výběrem (střecha 120, dlažba 40, zeleň 300 m²); mapa startovala na zoomu 15, parcely se kreslí až od 16; pokyn „klikni na dům“ v drobném textu pod mapou; 9 polí v Kroku 2; CN, C, váha nasycení ve výsledku; hlavička a upozornění na mobilu 297 px. Tři klikací náčrty (A průvodce, B mapa s vysouvacím panelem, C nejdřív odpověď) v artefaktu na claude.ai; **uživatel vybral A**.
- **Blok 1** (commit 7fb2251) - kostra: pruh průběhu 1-5 (kroky klikací po výběru pozemku), Zpět/Dál přilepené dole; krok 1 mapa velká (mobil celá šířka a výška okna minus 330 px, min. 320 px; desktop 7/11 šířky), od kroku 2 mapa 120 px (mobil) / 260 px přilepená vlevo (desktop), bez ovládacích prvků, klepnutí = Změnit místo; start zoom 16 na střed města; hlavička na telefonu jeden řádek záložek; upozornění „Zjednodušený model pro osvětu, ne projekt. Nevalidováno. Nic se neukládá.“ jako jeden rozbalovací řádek (celá aplikace). Odstraněny řádky „Podzemní voda / Intravilán (zástupně)“ - nebyly z dat.
- **Blok 2** (62fb7aa) - obsah: krok 1 po výběru hned první číslo (odtok ze střech + přirovnání k vanám 🤔); krok 2 tři otázky s tlačítky (okapy; zpevněné plochy 0 / ~20 / ~60 / ~150 m²; půda A-D předvyplněná z BPEJ + návod na zkoušku vsaku) a „Upřesnit čísla“ (původní pole); krok 3 kolik spadne, kolik odteče, odkud nejvíc, rok - tabulka s CN a součiniteli schovaná v „Jak se to počítá“; krok 4 průběžný součet, 3 nejlepší opatření, „Další možnosti (n)“, „Nehodí se sem (n)“ s důvody; krok 5 modrý motivační box (m³, vany, rok, 200 domácností, odkazy na Celé území a Katalog), pruhy teď / s opatřeními, „Na co to nestačí“ (jen když je co srovnávat), upozornění nevalidováno a značky. **Výchozí zpevněné plochy 0 m² místo 40** (dřív se 40 m² tiše odečítalo od zeleně, u parcely jen s domem vycházelo „0,0 m³ zůstane u tebe“).
- **Blok 3** (fe6fbb7 + oprava) - hledání adresy a parcely přes **vyhledávací službu RÚIAN ČÚZK** (`ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/Vyhledavaci_sluzba_nad_daty_RUIAN/MapServer/exts/GeocodeSOE`, `suggest` + `findAddressCandidates` s `magicKey`, `outSR=4326`) ✅ ověřeno živě z GitHub Pages (Masarykova 445 -> parcela 1020); filtr na Koryčany, Blišice, Jestřabice, Lískovec, Mouchnice a PSČ 76805 / 68333; mimo území hláška. „Jsem tady“ = poloha prohlížeče, jen posun mapy a kruh přesnosti, parcelu nevybírá. Stav v odkazu `#pozemek?k=krok&p=kod_ku:cislo,...&o=okapy&z=dlažba&s=půda&d=déšť&m=opatření` (ruční režim `r`, `g`), tlačítko Poslat odkaz (sdílení telefonu / schránka / pole ke zkopírování). Oprava: výběr parcel ve `L.featureGroup` (přiblížení na výběr předtím tiše selhávalo).
- Kontrola po každém bloku: `node web/test_jadro.js` VŠE OK; headless Chromium desktop 1300 + mobil 390, světlý i tmavý, průchod kroky 1-5, bez chyb JS, bez vodorovného posouvání; obnovení stavu z odkazu dává stejný výsledek. `window.TEST_HOOK` v aplikaci = pomocník pro automatickou kontrolu (vybere parcelu s RD), aplikace ho sama nevolá.

### Rozhodnutí (relace 11)
- 21. 10. 2026 večer - **Výchozí déšť v Můj pozemek = 10 mm, běžný déšť** (uživatel: web má řešit časté situace, ne vzácné epizody). Četnost z denních úhrnů ČHMÚ Koryčany 1991-2019 ✅ (histogram v `srazky_chmi.json`): den nad 10 mm asi 17× za rok, nad 20 mm asi 5×, nad 30 mm asi 1,6×. Tlačítka: běžný 10 / silný 20 / liják 32 mm (N2); 53, 87 a 94 mm jen v „Jak se to počítá“. Při 10 mm trávník na půdě A-C nic neodvede (práh vsaku nad 10 mm), odtéká jen ze střech a dlažby. Popisek 20 mm v Celém území a u hráze opraven z „běžný letní liják“ na „silný déšť, asi 5× za rok“; Nahrazuje rozhodnutí z 20. 10. „výchozí N10“ pro Můj pozemek.
- 21. 10. 2026 18:16 - **Výchozí déšť VŠUDE v aplikaci = 10 mm, běžný déšť** (uživatel: sjednotit na častější případ, jiný scénář si člověk vybere). Platí pro Můj pozemek, Celé území (domácnosti, krajina, velké střechy) i Hráz na potoce; ve všech výběrech skupina „Běžné deště“ 10 / 20 mm, pak návrhové 6h N2/N10/N100 a další. Nahrazuje rozhodnutí z rána „Celé území = 20 mm“. Při 10 mm krajina téměř vše vsákne (Ia při průměrném CN 72,5 je asi 19 mm) - panel krajiny a hráze to při malém odtoku řekne a navrhne silnější déšť. Výpočty beze změny. Zároveň opraveno vodorovné posouvání na telefonu v Celém území (široké tabulky) a v Katalogu (dlouhé štítky).
- 21. 10. 2026 - Můj pozemek = varianta A, průvodce po krocích (uživatel). Z varianty C převzato první číslo hned po výběru domu.
- 21. 10. 2026 - Hledání adresy přes vyhledávací službu RÚIAN ČÚZK. Síťové služby ZÚ jsou zdarma, při nepřiměřeném zatížení může ZÚ uživatele zablokovat ✅ (Zásady užívání dat a služeb ZÚ, 23. 3. 2026); otevřená data ČÚZK CC BY 4.0 ✅; výslovnou licenci samotné vyhledávací služby jsem nedohledal. Hledaný text jde na server ČÚZK - napsáno pod mapou.
- 21. 10. 2026 - Výchozí zpevněné plochy 0 m² (Claude; mění výchozí vstup, ne výpočet). Kategorie 20 / 60 / 150 m² jsou orientační 🤔.
- 21. 10. 2026 - Výpočty v Můj pozemek beze změny; měnilo se jen uspořádání a texty.

- 21. 10. 2026 18:30 - **Výsledek Můj pozemek jako východisko pro Celé území** (uživatel). Celé území má přepínač „Jedna domácnost: průměrná v obci / jako můj pozemek“ (druhý jde zapnout až po výběru pozemku); krok 5 má tlačítko „Co kdyby to udělali i ostatní?“, které přepne a předá i zvolený déšť. V režimu „jako můj pozemek“ se pro každou zapojenou domácnost počítá s plochami, půdou, okapy a všemi zaškrtnutými opatřeními z Můj pozemek (stejná funkce `zadrzeni()` jako v kroku 5, vytažená z `recalc`), počet domů a podíl zapojených zůstávají z Celého území; text výslovně říká, že jde o „co kdyby“, ne odhad pro obec. Průměrný režim beze změny. Výpočty beze změny.
- 21. 10. 2026 19:10 - **Krok 5 motivační a pozitivní** (uživatel): místo „Na co to nestačí“ (procenta z objemu deště na území, povodeň na Kyjovce) zelený box „Při N domácnostech srovnatelné velikosti zůstane při jednom běžném dešti (10 mm) zhruba X m³ vody v půdě a zahradách místo v kanálu. To je rozdíl mezi „odteklo“ a „zůstalo“, který může měnit poušť v oázu.“ Duplicitní věta o 200 domácnostech z modrého boxu odstraněna. Upozornění „nevalidováno“ a vysvětlivky značek jen v hlavičce (řádek v kroku 5 odstraněn 19:18, uživatel); srovnání s celým územím a povodní zůstává v Celém území (u-limit).
### Další kroky
- **Další chat: rozšíření katalogu o příklady dobré praxe** (voda a ochlazování při vlnách veder, zahraniční zdroje z podobného klimatu, bez dotací) - zadání `docs/KATALOG-RESERSE-ZADANI.md` (21. 10. 2026).
- Uživatel: vyzkoušet na svém telefonu (hledání adresy, Jsem tady, posun mapy prstem, Poslat odkaz) a dát zpětnou vazbu k textům.
- Na úzkém telefonu padá tlačítko „Jsem tady“ na druhý řádek (mapa o ~50 px níž) - doladit podle zpětné vazby.
- Napojit opatření katalogu na skutečný pozemek (sklon a půda z vybraných parcel už jsou) a tůň/průleh u potoka - model.

### Na co ses nezeptal (relace 11)
- Sdílený odkaz obsahuje čísla parcel. Vlastník je v katastru veřejně dohledatelný, takže kdo odkaz dostane, může zjistit, čí je pozemek. Aplikace nic neukládá, odkaz posílá jen sám uživatel. Stačí upozornění u tlačítka, nebo mají být parcely v odkazu vynechané (pak by se obnovily jen odpovědi)?
- Má odkaz pro leták vést rovnou na Můj pozemek (`#pozemek`), nebo na Jak bylo? Obojí funguje.
- Přirovnání „plných van po 150 l“ je odhad 🤔. Chceš jiné (sud 200 l, konev 10 l, cisterna 10 m³)?
- Mobilní data: Můj pozemek stahuje parcely (4,5 MB) a rastry (~5 MB). Na zahradě se slabým signálem to může trvat. Zmenšit (ořez parcel na intravilán, hrubší rastry)?

### Předpoklady (relace 11)
- „Nevím“ u okapů se počítá stejně jako dřív (výpočet ho nerozlišuje), v textu je jen nápověda, jak to zjistit.
- Déšť N10 53 mm je v tlačítkách „velký“ (v rozbalovacím seznamu zůstává „vzácný“).
- Poloha telefonu parcelu automaticky nevybírá (přesnost GPS v zástavbě bývá 5-20 m 🤔, vybrala by se sousedova).
- Testy na skutečném dotykovém telefonu jsem neudělal; ověřeno v emulaci 390 px a v prohlížeči v aplikaci.

## Počasí - „Jak bylo“ (relace 9, 21. 10. 2026)

Zadání: `docs/POCASI-ZADANI.md`. Výsledek: záložka **Jak bylo** je první a výchozí v `index.html`, data se sbírají sama.

### Hotovo
- **Automatika**: `.github/workflows/pocasi.yml` běží 2x denně (05:17 a 17:17 UTC), spouští `tools/12_pocasi.py --mesicu 3`, pak `tools/build_dummy.py`, commit `[bot] počasí YYYY-MM-DD`. Ověřeno 21. 10.: GitHub Actions dosáhnou na opendata.chmi.cz, sap.pmo.cz, hladiny.cz i hladiny-vox.pwsplus.eu (z prostředí Claude ne) a umí pushovat do main. Ruční spuštění: záložka Actions -> „Pocasi - denni sber“ -> Run workflow (vstup `mesicu`, např. 10 = doplnit od ledna).
- **`tools/12_pocasi.py`**: ČHMÚ recent daily JSON pro Koryčany (0-203-0-41701068002, jen srážky) a Nemochovice (0-203-0-41503035001: T AVG, TMA/TMI 20:00, H, F, SRA), vyřazuje QUALITY >= 4; scrape tabulek KS Koryčany (Povodí Moravy, 24 h) a Nemotice_SR (hladiny.cz, ~10 h) -> přírůstkové CSV archivy `data/pocasi/pmo_korycany.csv`, `nemotice.csv` (místní čas); ET₀ Hargreaves-Samani FAO-56 rov. 52, Ra rov. 21-24 pro 49,11 N; výstup `data/pocasi/denni.json` (den -> P_kor, P_pmo, P_nem, T, Tmin, Tmax, H, F, ET0, bil, zdroj_P), slučuje se s předchozím stavem. Test v režimu `--vzorek`.
- **`tools/13_normaly_pocasi.py`** (jednorázově) -> `data/pocasi/normaly.json`: měsíční normály (P Koryčany 1991-2020 = 632 mm; T/Tmin/Tmax/ET₀/bilance Nemochovice 2001-2025), denní křivka T a ET₀ (okno 15 dní), ročníky (P po měsících 1921-2025, 88 úplných let; T/ET₀/bil/tropické/mrazové dny 2001-2025), rekordy po měsících. Vstup = historical_csv ČHMÚ (daily/precipitation, temperature, humidity, wind), stahuje se přes Actions nebo PC do `data/pocasi/vzorek/` (gitignore).
- **Záložka Jak bylo** (`build_dummy.py`, data v balíčku `D.pocasi`, grafy vlastní SVG): 1) dlouhý pohled - roční srážky 1921-2025 s 10letým průměrem a normálem; 2) 2001-2025 bilance/ET₀/teplota/tropické dny + 4 karty s průměrem 2016-2025 vs 2001-2010 a lineárním trendem na dekádu; 3) detail období (posledních 30/42/90 dní, od začátku roku, roční období, měsíce, rok, vlastní od-do): karty srážky / teplota / ET₀ / bilance proti normálu přepočtenému na stejné dny, denní graf, extrémy, srovnání ročníků (uzavřené měsíce uvnitř období proti stejným měsícům 1921-2025), callout „Jak to číst“ (ET₀ = referenční výpar, P-ET₀ = klimatický deficit), zdroje.

### Co data říkají (stav 21. 10. 2026, předběžná data ČHMÚ)
- Roční srážky neklesají: průměr 2016-2025 624 mm, normál 632, 1961-1990 608. Teplota Nemochovice +0,46 °C / 10 let (2001-2025), ET₀ +14 mm / 10 let, tropické dny 12 -> 18 za rok (+3,5 / 10 let), bilance P-ET₀ záporná ve všech úplných letech, nejhůř 2018 (-426 mm).
- 2026: leden-září 289 mm = nejsušší z 90 let řady (září z Nemochovic); léto VI-VIII 112 mm = 4. nejsušší z 92; max 37,4 °C 5. 8. (rekord řady 2001-2025 byl 35,6); 28 tropických dní (rekord 29 v 2024); ET₀ do 19. 10. 907 mm, bilance -613 mm.

### Rozhodnutí (relace 9)
- 21. 10. 2026 (relace 10, uživatel): dlouhý pohled 2001+ ukazuje i letošní neúplný rok (2026*, z denních dat `denni.json`): bilance a ET₀ jako součet do posledního dne, tropické dny; průměrná teplota se za neúplný rok nekreslí. Karty trendů zůstávají z úplných let. 3 nejsušší roky a deficit bilance seschlou barvou (--dry), karta tropických dní rudý proužek.
- ET₀ = Hargreaves-Samani (shodné s napajedlaci.cz), ne Penman-Monteith; ET₀ se prezentuje jako referenční výpar a P-ET₀ jako klimatický deficit, ne odtok.
- Srážky „Koryčany“ v pořadí: ČHMÚ Koryčany (manuální, chodí ~6 týdnů pozadu) -> suma hodin KS Koryčany PMO za klimatologický den 06-06 UTC (jen úplných 24 h) -> Nemochovice; zdroj je u každého dne (`zdroj_P`) a v grafu (světlejší sloupec = náhradní stanice).
- Referenční období T a ET₀ = 2001-2025 (Nemochovice měří od 12/2000), ne 30letý normál; na stránce napsáno.
- Trend = lineární regrese přes 25 let bez testu významnosti; u T a tropických dní jasný, u ET₀ a bilance slabý.
- Datum denního úhrnu ČHMÚ = začátek klimatologického dne (DT 06:00 UTC), stejně jako v docs/SRAZKY.md.
- 22. 10. 2026 (uživatel): srozumitelné názvy místo odborných - „srážky minus výpar“ (voda zbyla / chyběla) místo „bilance P - ET₀“, „možný výpar“ místo „ET₀“; odborný termín jen v „Jak to číst“. Osy grafů na kulaté hodnoty (dřív polovina maxima, např. 478 mm, vypadala jako konkrétní hodnota). Dlouhý pohled 2001+ rozdělen na dva grafy: Voda (srážky minus výpar + možný výpar) a Horko (tropické dny jako body + trend, průměrná roční teplota jako čára, tooltip s nejteplejším dnem roku). Průměrná teplota všude označena jako průměr dne i noci; denní graf detailu má navíc čáru nejvyšší teploty dne a hranici 30 °C.
- 22. 10. 2026 (uživatel): ukazatele horka. `13_normaly_pocasi.py` počítá navíc supertropické dny (Tmax ≥ 35 °C), tropické noci (Tmin ≥ 20 °C) a letní maxima (průměr denních maxim VI-VIII, jen s ≥ 89 dny) + `leto_normal` 2001-2025; prahy podle ČHMÚ, Tisková informace Klimatologické léto 2025 (2. 9. 2025) ✅. Nový workflow `.github/workflows/normaly.yml` stáhne historical_csv ČHMÚ a přepočítá `normaly.json` sám po změně skriptu, jinak ručně (Actions -> Normaly pocasi -> Run workflow; v březnu 2027 kvůli ročníku 2026). Graf Horko: tropické dny (kruh), supertropické (kosočtverec), tropické noci (prázdný kruh), letní maxima (čára, pravá osa), automatická hláška o rekordu letošního roku; rok s úplnou teplotou se kreslí i bez srážek (2020), osa x po letech (chybějící rok = mezera). Detail: čáry 30 a 35 °C s popiskem, body tropických a supertropických dní na čáře maxim, extrémy doplněny o supertropické dny a tropické noci. Co data říkají: 2026 předběžně 8 supertropických dní (2001-2025 nejvíc 3 v roce 2013 a 2015) a letní maxima 27,6 °C (dosud nejvíc 27,3 °C v roce 2003); průměr letních maxim 2001-2025 25,4 °C.
- 22. 10. 2026 (uživatel: z grafů vypadly roky 2010 a 2020): příčina = chybějící data (Nemochovice teplota V-VII 2010, Koryčany srážky IX 2020), grafy navíc rok vynechaly a ostatní posunuly. `13_normaly_pocasi.py` doplňuje chybějící dny z okolních stanic: srážky Koryčany z nejbližší stanice, která ten den měřila (Brankovice 4,8 km, Střílky 4,9, Nemochovice 7,8, Bukovany 9,0; přepočet poměrem úhrnů na společných dnech: 1,068 / 0,984 / 1,099 / 1,02), teplota Nemochovice ze stanice s nejmenší odchylkou po měsíčním posunu (Staré Město, RMSE Tmax 0,85 °C). Denní rekordy a nejteplejší/nejchladnější den roku jen z měření na stanici. V ročnících pole `dopl` (dní, stanice); v grafech od 10 doplněných dní světlejší sloupec / bod s čárkovaným okrajem, v popisku stanice a počet dní. Osa x všech dlouhých grafů po letech (chybějící rok = mezera). Výsledek (po doplnění i ze vzdálenějších stanic s dlouhou řadou: Litenčice, Bučovice, Ždánice, Kyjov, Buchlovice, Morkovice-Slížany, 10-15 km): srážková řada 1921-2025 kompletní, 105 let, doplněné dny v letech 1944-1954, 1978-1981, 1987, 2020; doplněný rok = tečka pod osou (původně zesvětlení s čárkovaným okrajem, uživateli to připadalo jako díry). Pozor: dřívější graf mezery neukazoval jen proto, že chybějící roky přeskočil a ostatní posunul (popisky let neseděly); 2010 vychází jako jediný rok s přebytkem (+112 mm, mokrý rok 892 mm); normál srážek 1991-2020 632,9 mm (dřív 632,0 bez září 2020).

### Další kroky
- Uživatel: zkontrolovat záložku na mobilu a v tmavém režimu; detaily doladit nakonec.
- Odkaz na hladinu Kachníku (MERENI.md) a hodinová data KS Koryčany / Nemotice do detailu, až se archiv naplní (po týdnech).
- Kontrola ET₀ proti měřenému výparu Nemochovice (prvek E, historical_csv `evaporation/`, od 2000) - do validace (fáze 6).
- Delší teplotní řada (Kroměříž nebo Brno-Tuřany od 60. let) pro silnější trend - doplněk.
- Licence: podmínky otevřených dat ČHMÚ (opendata.chmi.cz) zapsat do VRSTVY.md; Povodí Moravy a hladiny.cz podmínky neuvedeny -> zobrazovat jen agregace, zeptat se.
- Historical_csv ČHMÚ se doplňuje do února: v březnu 2027 znovu spustit `13_normaly_pocasi.py` (ročník 2026 do řad).

### Na co ses nezeptal (relace 9)
- Co se stane, když stanice změní formát nebo adresu: workflow skončí chybou a data se přestanou doplňovat tiše. Chceš e-mail z GitHubu při neúspěšném běhu (Settings -> Notifications -> Actions)?
- „Jak bylo“ ukazuje jen Koryčany; Jestřabice, Blišice a Lískovec mají stejná čísla (jedna stanice). Stačí to říct v textu?
- Má se denní graf dát i do `stav.html` (pro město), nebo jen odkaz?

## Rozhodnutí
- 21. 10. 2026 - ~~Výchozí déšť v záložce Celé území = 20 mm~~ (nahrazeno večer: všude 10 mm, viz relace 11), v panelech domácností, krajiny i hráze (uživatel). Můj pozemek zůstává na N10 53 mm.
- 21. 10. 2026 - **Dolní hranice modelu = jez na Kyjovce před Mouchnicemi** (uživatel), ne profil pod soutokem podle D8. Důvod: soutok Stříbrníku s Kyjovkou a mokřiny v nivě jsou území, které si říká o obnovu mokřadů. Platí „jen obec Koryčany“ pro budovy; parcely navíc k. ú. Mouchnice (niva u jezu, 12,8 ha bez parcel jinak). Starší rozhodnutí z 19. 10. o profilu pod soutokem je tím nahrazeno.
- 21. 10. 2026 - **Hráze: informace, ne strašení** (uživatel). Nad 2 m: vodní dílo, projekt + povolení vodoprávního úřadu, projektant navrhne těleso a bezpečnostní přeliv. Nad 1 m a nad 1 000 m³ (u tůně horní mez rozsahu): technickobezpečnostní dohled (MZe 2016 ✅⏳). Vždy poznámka: povolení vodoprávního úřadu + dohoda se správcem toku. Výběr výšky 0,5-4 m. Panel „Hráz na potoce“ má vlastní výběr deště (N2/N10/N100 6 h, 20 mm, 94 mm) a zelenou poznámku o bobrovi (povolení nepotřebuje; na Kyjovce žije, hráze místy skoro 1 m - pozorování uživatele; silně ohrožený druh ✅ Ametyst).
- 21. 10. 2026 - **Nádrže v0.3** (blok O): hráz se staví jen na toku ČÚZK; práh 0,25 km² mezi zátopou DMR a tůní v údolnici (= práh údolnic v 02); zátopa pod 20 buněk -> odhad z profilu; tůň jako rozsah V-údolí až ploché dno (vlastní geometrická úvaha 🤔). Vypálení toků (−2 m) jen pro směr odtoku a povodí hráze, objemy z původního DMR. **Globální `smer`/`akumulace` a povodí zůstávají z nevypáleného terénu** (rozpor u ústí Stříbrníku, viz Rozpracováno).
- 21. 10. 2026 - **Střechy a zpevněné plochy zůstávají na součiniteli ČSN (konzervativně), ale s počáteční ztrátou 1 mm** na každý déšť (smáčení, prohlubně; = Ia pro CN 98 podle TR-55 ✅⏳). Roční odtok z nepropustných ploch tím je 510 mm místo 632 (histogram denních úhrnů 1991-2019). Rozhodnutí uživatele: zadržení malých úhrnů na střeše zachovat.
- 21. 10. 2026 - **Sklon do CN zeleně nevstupuje** (rozhodnutí Claude na žádost uživatele): české metodiky ho nemají, zahraniční úpravy (Sharpley & Williams 1990, Huang 2006) jsou kalibrované jinde a jejich vztah mám jen z paměti 💻; vliv pár bodů CN = desetiny m³ na zahradě. Sklon se řeší u vhodnosti opatření (Z01 do 5 %, Z03 průleh nad 5 %) a u součinitelů zpevněných ploch (ČSN). Kód úpravy odstraněn.
- 20. 10. 2026 - **Návrhový déšť = 6h úhrny ČVUT/ČHMÚ 2023** (N10 53 mm výchozí), ne denní Gumbel ze stanice (zůstává jen pro srovnání, odhad). Počáteční nasycení se bude řešit vážením CN2/CN3 podle qAPI z metodiky, ne přepočtem na IPS I/III. Čísla v aplikaci: citace metodiky + "rastr 1 km".
- 20. 10. 2026 - **Parcely a budovy z katastru se používají** (ČÚZK INSPIRE CP + BU, otevřená data CC BY 4.0). Pravidlo o osobních údajích se týká vlastníků, LV a adres - ty se nestahují. Parcelní číslo je veřejný identifikátor pozemku a v aplikaci se zobrazuje. (Opraveno dřívější mylné rozhodnutí z téhož dne, že se katastr nenačítá - upozornil uživatel.) Zpevněné plochy v datech nejsou, zadává uživatel.
- 20. 10. 2026 - **Srážky v katalogu = ČHMÚ Koryčany 632 mm** (místo Kroměříž 571,5); vzorce "A × 0,5715" přepsány na 0,632.
- 19. 10. 2026 - **Rastry pro web zůstávají v mřížce S-JTSK** (ne warp do Mercatoru): D8 a sousednost platí jen v původní mřížce; převod souřadnic dělá polynom 2. řádu z pyproj (v `rastr.json`), zobrazení převzorkováním v JS. Pásma jako 8/16bit PNG (bez knihoven, bezztrátově), 5 MB celkem - pro verzi 1 přijatelné; ořez na území modelu až bude třeba.
- 19. 10. 2026 - **Odtok SCS-CN se počítá po buňkách a sčítá** (ne z průměrného CN) - vzorec je nelineární; shoda s 06_cn.py.
- 19. 10. 2026 - **Nádrž = zatopení terénu pod hladinou** uvnitř povodí hráze, bez tvaru hráze a ztrát; viditelně označeno jako orientační.
- 19. 10. 2026 - **Srážky ze stanice ČHMÚ Koryčany** (ne Kroměříž, ne interpolace); pro lesní část Chřibů orientačně Staré Hutě. Stanice 8-9 km daleko se neberou jako měření nad povodím pro přívaly (1. 8. 2026: 21 mm/h Nemochovice vs. 5 mm Koryčany) - pro validaci je nutný srážkoměr v povodí (VD Koryčany nebo škola u Kachníku).
- 19. 10. 2026 - **Data ČHMÚ stahuje skript na PC** (opendata.chmi.cz je z Claude blokované); surovina mimo git, do gitu jen souhrnné JSON.
- 19. 10. 2026 - **HSP náhradně z BPEJ (SPÚ, otevřená data) + Janeček tab. 2.2**, lesy a intravilán doplněny nejbližší bonitovanou plochou a označeny jako odhad. Data VÚMOP, až přijdou, se vymění jedním parametrem (`--vumop`), navazující výpočty se přepočítají .bat souborem. Uživatel chce rychle do vizualizace a ladění; přesnost HSP v lesích je známá slabina, viditelně označená.
- 19. 10. 2026 - **CN podle Janeček 2012 (IPS II, Ia = 0,2 S)**, urbánní třídy z TR-55; stáří zdroje 2012 přijato (fyzikální metoda). Výchozí stavy: orná konzervativně (obilniny Př Šp), TTP > 75 %, les střední; nepropustné 98; voda 100. Druh lesa CN nemění.
- 19. 10. 2026 - **Využití půdy ze ZABAGED přes WFS, ne z 5,8GB GPKG ani WMS obrázku**: WFS dává vektor s atributy (druh lesa, typ zahrady/sadu, typ areálu), stahuje se jen bbox, skript to zvládne sám. Komunikace jako linie 5 m, budovy z INSPIRE BU (střed buňky, bez nadsazení plochy).
- 19. 10. 2026 - **Rozvodnice ověřeny proti ČHP** (ZABAGED) - hranice modelu se nemění.
- 19. 10. 2026 - **Jen Koryčany.** Model řeší rozhodování jedné obce, ne mikroregionu: budovy jen z obce Koryčany (588601), sousední obce (Střílky u SV rohu) se nestahují. Platí i pro další vrstvy.
- 19. 10. 2026 - **Toky z ČÚZK HY-NET, ne DIBAVOD**: jasná licence CC BY 4.0 a aktuální data (10/2026); DIBAVOD A02 je z r. 2006 a bez uvedené licence. Cena: HY-NET nenese názvy toků.
- 19. 10. 2026 - **Budovy bez identifikátorů**: do GeoJSON jde půdorys, účel (RÚIAN), část obce, plocha, podlaží, id dílčího povodí. Č.p., adresy, ID RÚIAN/ISKN se nezapisují (pravidlo projektu). Ořez = těžiště v polygonu území modelu.
- 19. 10. 2026 - **Hranice modelu = hráz VN Koryčany nahoře, profil Kyjovky pod soutokem se Stříbrníkem dole.** Odtok z nádrže je řízený, povodí nad hrází se nemodeluje (a je navíc oříznuté rastrem). Území modelu = 19,9 - 5,8 = **14,1 km²**, polygon `typ: uzemi_modelu` v `data/povodi.geojson`; v `rozvodnice_body.json` má bod id 3 příznak `vyloucit_z_modelu`. Uživatel potvrdil 19. 10. (body 1-3: hráz jako hranice, profil pod soutokem OK, Stříbrník = potok podél ulice Lhotka kolem rybníka Kachník, ústí do Kyjovky u Petrželky). Východní listy BUCO15-18 se nestahují.
- 19. 10. 2026 - **Hydrologie bez externích knihoven**: whitebox při prvním importu stahuje binárku z whiteboxgeo.com/GitHubu (v Claude 403, u uživatele nejisté), pysheds táhne numba. Vyplnění depresí, D8 a akumulace napsány v numpy/scipy přímo ve skriptu; na 2,4 M buněk 30 s. Nerozhodovat znovu, dokud rastr nepřesáhne ~10 M buněk.
- 19. 10. 2026 - **Hlavní profil = Kyjovka těsně pod soutokem se Stříbrníkem** (automaticky z dat), ne hlásný profil ř. km 75,69 - ten leží nad soutokem, takže by vynechal povodí Stříbrníku (4,2 km², celé jižní zázemí města). Hlásné profily 75,69 a 1,07 jsou v datech jako dílčí povodí (id 1, 2). Změna profilu = úprava `data/rozvodnice_body.json` a nové spuštění .bat.
- 19. 10. 2026 - **Uzávěrové body obcí Lískovec, Blišice, Jestřabice** = tok procházející středem obce (okruh 300 m) - dávají jen malá povodí potůčků (0,4-0,7 km²). Pro model "co steče na obec" stačí; kdo chce jiné vymezení, upraví JSON.
- 19. 10. 2026 - **Lískovec leží uvnitř rastru** (17.18 E, 2 km severně od Koryčan); dřívější obava o západní okraj byla mylná. Naopak chybí východ: povodí Kyjovky nad VN Koryčany pokračuje za -555000 (listy BUCO15-18).
- 21. 10. 2026 - **Synchronizace repozitáře na PC dělá Claude** (propojení s počítačem, zápis tracked souborů do `...\korycany-voda\repo`), uživatel nic nestahuje z GitHubu. `.git` na PC je starý a s GitHubem nesouvisí - pravda = GitHub main.
- 19. 10. 2026 - **Komunikace s uživatelem při spouštění skriptů**: uživatel není programátor. Žádné příkazy do terminálu, žádný git. Vše jako jeden soubor `.bat` ve složce `repo\tools`, Claude ho zapíše přímo na PC uživatele (propojení s počítačem) a instrukce píše krok za krokem: kterou složku otevřít, na co poklepat, co se objeví, co napsat zpět. Výstupy si Claude stahuje z PC sám. Nepsat "uložil jsem do tvé složky" bez cesty - uživatel hledal soubor na GitHubu.
- 19. 10. 2026 - **Listy SM5 BUCO**: první číslice = sloupec (západ -> východ), druhá = řádek (sever -> jih). Koryčany = BUCO37. Dřívější opačný výklad byl chybný.
- 19. 10. 2026 - **Rozlišení modelu 5 m všude, i v intravilánu.** DMR 5G je prořídlý TIN (0,07-0,15 bodu/m²); 1 m grid by byl jen interpolace a falešná přesnost. Dřívější záměr 1 m pro intravilán zrušen. Výšky = lineární interpolace TIN (Delaunay), buňky mimo obal NoData.
- 19. 10. 2026 - **Umístění dat na PC uživatele**: `korycany-voda\data\*.laz` (vstup, mimo git), výstupy skriptů do `repo\data\dmr\` (v .gitignore). Lehké odvozené vrstvy (GeoJSON, info JSON, PNG náhled v docs/img) se do gitu dávají po kontrole.
- 19. 10. 2026 - **Repozitář** github.com/Skauti-Korycany/korycany-voda: `data/` (JSON + schéma), `tools/` (build skripty, vendor Leaflet 1.9.4 BSD-2), `prototyp/` a `index.html` (Pages), `docs/` (sumáře). Licence: kód MIT, data a texty CC BY 4.0. Velká rastrová data (LAZ, TIF) do repozitáře nepatří.
- 18. 10. 2026 - **Rozhraní**: dva režimy nad jedním jádrem a jedním JSON; pořadí filtrů místo -> data -> preference; řazení "m³ na jednotku pracnosti"; povinné "Nehodí se sem" a "Na co to nestačí"; stav v URL hash; mobil první; zkouška vsaku (jáma, 30 min) jako vstup uživatele.
- 18. 10. 2026 - **Datový formát**: JSON generovaný Python skriptem (zdroj pravdy), MD = dokumentace. "Odhad" a "kvalitativně" se nesčítají.
- 18. 10. 2026 - **Ceny**: jen s doloženým zdrojem a datem; jinak "cena neověřena". Neověřený údaj (poldr/hráz) vyřazen.
- 18. 10. 2026 - **Les a voda**: "listnatý les zadrží víc vody" se nepoužije (AV ČR, Liz ✅); přínos smíšeného lesa = odolnost porostu.
- 18. 10. 2026 - **Zásahy v korytě (T03, LES01)**: vždy dohoda se správcem + souhlas vodoprávního úřadu (§ 17, § 46; ověřit e-Sbírka).
- 18. 10. 2026 - **Financování**: NPO POPFK ukončený; hlavní cesty OPŽP 1.3.4, AOPK OPŽP ZMV, PPK B, agrolesnictví (jen zemědělec). Zahradní opatření jednotlivce: vlastní peníze.
- 18. 10. 2026 - **Právní rámec drobných tůní** (✅): bez hráze mimo koryto nejsou vodním dílem (§ 55 odst. 3); nad 300 m² do 1,5 m ohlášení (§ 15b); do 300 m² 💻 bez povolení - ověřit na ORP Kroměříž.
- 18. 10. 2026 - **Albedo (S04)**: účinek na budovu ano, na vzduch obce jen plocha "ochlazených střech".
- 18. 10. 2026 - **Větrolamy, pásy, břehové porosty**: chráněná plocha (10-17 H), čas zpoždění odtoku, teplota vody (2-4 °C ✅ zahraniční), ne mm výparu.
- 16. 10. 2026 - **Katalog (odsouhlaseno)**: S04 zůstává; kontextová opatření zůstávají; Kč místo tříd; zemědělci/pachtýři nejsou cílová skupina - katalog pro vlastníky půdy (N01, N02), obec, školu, spolky, správce.
- 16. 10. 2026 - **Účel modelu**: udržení vody v území z přívalů a zpomalení vysychání; zploštění vlny vedlejší. Ne Qmax.
- 16. 10. 2026 - **Výpar je součást bilance**: "méně neproduktivního výparu, víc vody v půdě a biomase". "Malý vodní cyklus" jen metafora.
- 16. 10. 2026 - **Dvě měřítka účinku**: pozemek a území. Jedna tůň nikdy "neovlivní povodí".
- 16. 10. 2026 - **Drobná opatření = objekty s parametry**, ne úprava rastru.
- 16. 10. 2026 - **Výpočetní území**: intravilány + stékající svahy (podrobně); zbytek povodí kontext (WMS). Profil na Kyjovce pod Koryčany (🤔 ř. km 75,69, ověřit); dílčí součty za sídla. (Pozn. 19. 10.: rozlišení 5 m všude, viz výše.)
- 16. 10. 2026 - ÚSK ORP Kroměříž (2017) a KoPÚ (neproběhly) nejsou vstupy; KoPÚ lze vyvolat podpisy vlastníků nadpoloviční výměry (§ 6 odst. 3 zák. 139/2002 ✅).
- 15. 10. 2026 - QGIS se nepoužije; Python (rasterio, geopandas, whitebox); kontrola přes PNG náhledy.
- 15. 10. 2026 - Prostředí: Windows, Python 3.14.7, pip 26.2.1; nainstalováno laspy, lazrs, numpy, scipy, rasterio 1.5.2, matplotlib, pyproj ✅ (19. 10.).
- 15. 10. 2026 - Podklad Leaflet: ČÚZK ZTM WMTS + Ortofoto WMS. Historie: II. a III. vojenské mapování.
- 15. 10. 2026 - Hydrogeologická mapa ČGS: volat přes 4326.

## Otevřené otázky
- Povodí Jestřabic (Kratinka) leží z většiny západně mimo rastr (BUCO5x); zatím jen 0,7 km² uvnitř.
- Kanalizace Koryčany (jednotná/oddílná): nedohledáno online. Potvrdit u města (S02).
- Data Povodí Moravy: po odpovědi na žádost.
- ~~Nejbližší srážkoměrná stanice ČHMÚ~~ vyřešeno: Koryčany (manuální), Nemochovice a Staré Hutě (automatické). Vyřešeno 21. 10.: 8. 9. = šum čidla (docs/MERENI.md).
- Meliorace v území: žádost SPÚ (bezplatná) ✅; ISMS meliorace.vumop.cz (WMS nedohledána).
- ~~Geokodér pro zadání adresy~~ vyřešeno 21. 10.: vyhledávací služba RÚIAN ČÚZK funguje z GitHub Pages ✅; síťové služby ZÚ zdarma ✅; výslovná licence samotné služby nedohledána.
- Licence VÚMOP, NLI, MZe, ČHMÚ: zdarma bez jmenované licence; redistribuce dat vyžaduje souhlas.
- Zapojení školy: sekce M a U07; registr estudanky.eu pro M04; úložiště měření (fáze 5).
- Zdroj klimatických scénářů 2050/2090 s licencí - nedohledán (roční bilance P-ET mimo verzi 1).
- Půdoochranné podmínky v pachtovní smlouvě: smluvně možné 🤔, právní výklad neověřen.
- SPPK kódy nedohledané: D02 003 (rok), revitalizace toků, břehové porosty, ochranné výsadby.
- ~~R faktor~~ hotovo (rastr VÚMOP 2022). Krátké úhrny ČSN 75 9010 pro Koryčany chybí. Tab. 1.7 Janečka (exponent m) a seznam mělkých HPJ - ověřit v PDF.
- Licence repozitáře: MIT (kód) + CC BY 4.0 (data, texty) - potvrzení uživatele.

## Zvolené předpoklady
- Nádrže v0.3: vypálení −2 m (stačí, aby D8 šel po linii, objem neovlivní); kóta dna = minimum DMR v okolí 3×3 buněk; sklon dna z regrese 100 m proti proudu, min. 0,5 %; hráz max 300 m; semínko zátopy 7,5-40 m proti proudu; přeliv hlásit až dál než 15 m od osy hráze. Orientace HY-NET = po proudu (ověřeno na 44 liniích).
- Převod CN na CN3: standardní vztah SCS (Hawkins) - ověřeno 21. 10. proti příkladu v Kavka 2023 ✅ (81 -> 90,7). Hranice intervalů qAPI v tab. 6 bereme „do včetně“ (D 0,20 a E 0,40 leží přesně na hranici -> nižší váha CN3); metodika to neupřesňuje.
- Polynom WGS84<->S-JTSK platí jen uvnitř rastru (extrapolace mimo něj neověřena).
- Metadatové záznamy Micka institucí beru jako oficiální zdroj adres a licencí.
- DMR 5G: CRS přiřazeno EPSG:5514 natvrdo (LAZ ČÚZK CRS nenese); třída 8 = body modelu terénu; výškový systém Bpv 💻.
- Součinitele odtoku z tabulky tzb-info/ČVUT ✅; text normy neotevřen.
- Návrhový déšť zatím podle Brna (ASIO) ✅; pro Koryčany ověřit v normě.
- Srážky: normál Koryčany 632 mm ✅ (ČHMÚ); datum denního úhrnu = začátek klimatologického dne 06 UTC (ověřeno proti hodinovým datům 14.-15. 7. 2026); N-leté 6h úhrny ČVUT/ČHMÚ 2023 ✅ z jednoho bodu (rastr 1 km homogenní); tvary A-F převzaty z výstupu N10 a brány jako relativní pro všechna N (metodika to tak popisuje); licence dat ČHMÚ i ČVUT neotevřena/neuvedena.
- USLE faktory C a P z manuálu kalkulačky VÚMOP 2017 ✅⏳ a Janečka 2012 ✅⏳; m exponent Wischmeier 💻; délka svahu z akumulace D8 se stropem 300 m (nezná meze a cesty).
- Dopočty z měření jsou 🤔 z hodnot ve zdroji, ne autorův závěr.
- Paragrafy vodního zákona ověřeny jen na nestátním zrcadle bez data znění.
- Účinky leaky dams a stínění toku jsou zahraniční ✅; české měření nedohledáno.
- V prototypu jsou sklon, půda, počet domácností (1 050), průměrná střecha, plocha povodí (20 km²) a podíly sídel syntetické a jsou tak označené.

- Profil "pod soutokem" = první buňka, kde akumulace vzroste na 3× akumulace Stříbrníku; souřadnice hlásných profilů z odkazů na mapu edpp.cz (soustava stránkou neuvedena, hodnoty odpovídají S-JTSK).
- Depresní vrstva obsahuje hladinu VN Koryčany a umělé prohlubně (zářezy, lom) - pro "kde voda stojí" je nutné filtrovat podle sklonu a ortofota (fáze 3).

## Na co ses nezeptal a měl bys
- Chceš do žádosti na Povodí Moravy přidat i dotaz na návrhové průtoky Q_N v profilu pod Koryčany (ČHMÚ je poskytuje za úplatu)? Pro validaci modelu by to byla nezávislá kontrola.
- Kam odvádějí vodu velké střechy (průmysl, škola, úřad) - kanalizace, vsak, potok? V datech to není; otázka na město a provozovatele (souvisí s otevřenou otázkou kanalizace jednotná/oddílná).
- Zpevněné plochy u domů (dvory, vjezdy) nejsou v žádné vrstvě - ZABAGED je má jen jako "ostatní plocha v sídle". Pasport nebo klasifikace z ortofota?
- (relace 10) Mokřiny u soutoku: ZABAGED má v území jen 0,19 ha „bažina, močál“. Jsou v nivě zamokřené louky, které mapa vede jako TTP? Pro opatření „obnova mokřadu“ by pomohla tvoje poloha a fotky, případně zamokřené půdy VÚMOP (druhá žádost).
- (relace 10) Listy SM5: v STAV.md bylo „první číslice = sloupec západ -> východ“, podle rozsahů v dmr5g_5m_info.json je to obráceně (BUCO2x = východ, BUCO4x = západ). Zatím se nic nestahuje, jen poznámka.
- (relace 10) Nádrž v intravilánu (Stříbrník ve městě, Kyjovka v centru) vychází jako rozlití po nivě s hrází přes 300 m. Má ji aplikace vůbec nabízet, nebo tam rovnou psát „v zástavbě jen retence u domů a na veřejných plochách“?
- Jak velká smí být aplikace na mobilu? 5 MB rastrů jde snížit (ořez na území modelu, hrubší akumulace) - rozhodni po vyzkoušení test.html na telefonu.
- Má škola nebo oddíl vlastní srážkoměr u Kachníku? Bouřka 1. 8.: Nemochovice 21 mm/h, Koryčany 5 mm/den - bez srážkoměru v povodí jsou přívaly neověřitelné.
- Smí se data VOX použít ve veřejné aplikaci (graf hladiny)? Export je bez přihlášení, ale podmínky užití web neuvádí - zeptat se na městě.
- Stanice ČHMÚ Koryčany je manuální - víš, kde stojí a kdo ji odečítá? Pozorovatel může být partner projektu.
- Má město pasport zeleně nebo zpevněných ploch? Ušetřilo by ruční klasifikaci z ortofota.
- Chce oddíl nebo město využít výzvu AOPK ZMV (20. 10. - 3. 11.) nebo OPŽP 105 (do 17. 12.)?
- Jsou pole kolem Koryčan v LPIS vedené jako SEO/MEO? Lesy: kdo je vlastník?
- Kdo bude mít v organizaci Skauti-Korycany práva k repozitáři po tobě (aspoň dva správci)?
- Chceš vidět v náhledu i ortofoto/ZTM podklad místo stínovaného reliéfu? Jde to přidat přes WMS, ale náhled se pak generuje déle.

---

# Archiv: STAV.md k 15. 11. 2026 před zkrácením

## STAV projektu Koryčany resilience

Aktualizováno: 15. 11. 2026. Jen to, co je potřeba pro další vývoj. Architektura, data a pravidla: `CLAUDE.md`. Historie relací a odůvodnění starších rozhodnutí: `docs/STAV-HISTORIE.md` (číst cíleně).

### Fáze

| fáze | stav |
|---|---|
| 1 Vymezení a inventura | hotovo |
| 2 Datová příprava | hotovo |
| 3 Výpočetní jádro | `web/jadro.js` v0.3 + `J.pritok`, 40 testů OK. Chybí transformace vlny, bilance P-ET podle scénářů |
| 4 Rozhraní občan | funkční na GitHub Pages, ve zkoušce s lidmi |
| 5 Škola/expert + měření | nezačato |
| 6 Validace | ne -> aplikace nese "nevalidováno" |
| 7 Test a zveřejnění | neformální zkoušky; odkaz pro leták https://skauti-korycany.github.io/korycany-voda/#pozemek |

### Hotovo naposledy (14. 11.)

- Verze a datum v hlavičce/patičce z dat; počty RD sjednocené (1 076); náhled pro sdílení (OG, `docs/img/sdileni.png`), ikona.
- Mobil: mapová data se stahují až v Můj pozemek / Celé území (`nactiMapovaData()`); rastry bezeztrátově 6,6 -> 5,4 MB.
- Můj pozemek: přítok shora (`J.pritok`), klidné upozornění na cestu přívalové vody, průleh Z03 s vodou shora, jezírko/nádrž T07.
- Celé území kap. 3: mapa eroze orné půdy (USLE po buňkách, 3 scénáře).
- `tools/aktualizuj_z_githubu.bat`: stáhne main z GitHubu do složky repo na PC (nic nemaže).

### Hotovo naposledy (15. 11., zpětná vazba od čtenáře)

- Jak bylo: pevný nadpis podle dlouhých řad ("Prší stejně jako před sto lety. Je ale tepleji a krajina potřebuje víc vody."), perex a klíčová čísla z dat (633 mm v průměru, +0,5 °C / 10 let, tropické dny 12 -> 17); 858 mm z úvodu pryč, výpar vysvětlen v kap. 2 a srovnán se srážkami za stejné období (2001-2025: 648 mm).
- Graf srážek: průměry 1921-1950 a 1991-2020 jen nad svým obdobím, legenda (klouzavý průměr 10 let, průměr 30 let, tečka = doplněné dny).
- Kap. 3: "28 tropických dní, z toho 8 nad 35 °C"; kap. 4: četnost dnů >= 40 mm po třetinách řady (v rocnicich nové pole `Pmx`).
- "Jak to číst": odkud jsou data (stanice), průměr, normál (WMO ✅), klouzavý průměr, trend.
- Můj pozemek: svody v poměru 100/75/50/25/0 % do kanalizace (`i.kan`, `kanP()`); bez S02 mají opatření napojená na střechu jen část střechy, která už teče na pozemek. V hash `o=` číslo, staré `kanal`/`pozemek` se převedou.

### Hotovo naposledy (15. 11., měřené prameny a Kyjovka)

- `tools/15_pramen_kyjovka.py` + workflow `hydro.yml` (Actions): řady ČHMÚ do `data/hydro/*.csv` - vydatnost pramenů Koryčany PB0425 (1980-), Čeložnice, Lovčice (1959-), Staré Hutě; Kyjovka nad nádrží 483100 (denní průtok 1967-, stav 1989-) a pod přehradou 484000 (1964-), měsíční maxima, měrné křivky, N-leté průtoky.
- `tools/build_hydro.py` -> `data/hydro_rocni.json` (roční průměry z úplných let, trend, p). Výsledek: pramen Koryčany 0,27 -> 0,10 l/s (1981-1990 proti 2015-2024, p < 0,001), všechny 4 prameny klesají průkazně; Kyjovka nad nádrží 100 -> 59 l/s (1968-1977 proti 2016-2025, p 0,027); pod přehradou bez trendu (řízený odtok).
- Jak bylo: nová kap. 3 "Prameny slábnou a potoku ubývá" (2 grafy), čtvrté klíčové číslo, nadpis "Prší stejně jako před sto lety. Vody v krajině přesto ubývá." (teď doložený měřením). Kapitoly přečíslovány (horko 4, liják 5, letošek 6, výzva 7).
- Inventura dalších zdrojů (`tools/inventura_zdroju.py`, `docs/inventura/`, `docs/VRSTVY.md` kap. 5a).

### Hotovo naposledy (15. 11., zpřesnění výparu)

- `tools/16_vypar_data.py` + workflow `vypar.yml` (Actions) -> `data/vypar/*.csv`: denní T, TMA, TMI, H, F, sluneční svit SSV, globální záření RGLB_D a výparoměr VY pro Nemochovice, Staré Město, Kroměříž, Holešov, Brno-Tuřany, svit Strážnice; ET0 z Open-Meteo (ERA5) 1940-2025.
- `tools/build_vypar.py` -> `data/vypar_rocni.json`: ET0 Penman-Monteith FAO-56 (ea z RHmean, vítr 10 m -> 2 m, Rs ze svitu Angström 0,25 / 0,50, G = 0) proti Hargreaves-Samani.
- Výsledky: Koryčany 2001-2025 PM 702 mm/rok, HS 862 mm (HS o 23 % výš), Open-Meteo 823 mm. Bilance P - ET0: PM -65 mm (v minusu 15 z 24 let), HS -224 mm (24 z 24). Trend PM Koryčany +11 mm / 10 let, p 0,26 (neprůkazný). Dlouhé řady: Kroměříž 1956-2025 +17 mm / 10 let (632 -> 741 mm, p < 0,001), Holešov 1961-2025 +15 mm / 10 let. Složky Kroměříž 1961-2025 za 10 let: T +0,4 °C, H -0,7 %, F -0,08 m/s; svit Holešov +48 h.
- Kontroly: Angström 0,25 / 0,50 proti měřenému záření Holešov a Brno (4 520 dní): průměr sedí (11,77 proti 11,78 MJ/m²/den), RMSE 1,5; regrese a 0,21, b 0,57. PM se svitem proti PM s měřeným zářením: rozdíl 1 %. Výparoměr Kroměříž (76 měsíců): 81 mm/měs., PM 89, HS 109.
- Jak bylo kap. 2: rámeček "Zpřesnění" (text + graf výparu Kroměříž 1956-2025), doplněné "Jak to číst". Grafy kap. 2 a čísla "žízně" zůstávají zatím z HS a jsou označené jako horní odhad.

### Hotovo naposledy (15. 11., převod na Penman-Monteith)

- `12_pocasi.py`: `et0_pm()` (FAO-56 rov. 6), sluneční svit z recent dat Starého Města / Kroměříže / Holešova (pole `S`, `zdroj_S`), `zdroj_ET0`; ET0 se přepočítá pro všechny dny v `denni.json`. Náhrady při chybějícím měření: svit -> rov. 50 (+4 % za rok), vlhkost -> rov. 48 (+3 %), vítr -> 1,4 m/s (0 %).
- `13_normaly_pocasi.py`: ET0 Penman-Monteith 2001-2025 (9 039 dní vše měřeno, 92 dní bez vlhkosti a větru), `ET0_HS` po rocích pro srovnání, `rok.P_T`. Normál ET0 700 mm (dřív 858), bilance v minusu v 15 z 25 let (dřív 24).
- Workflow `pocasi.yml` a `normaly.yml`: push do větve běhu, web se generuje až po `git pull --rebase` (dřív konflikt v `index.html`, když se potkaly dva běhy). Vyzkoušeno na větvi.
- Jak bylo podle pravidla "laik / zvídavý": kap. 2 nový nadpis "V létě má krajina větší žízeň, než kolik naprší", jedna věta s čísly, graf, "Výparu přibývá" (Kroměříž) a rozbalovací "Pro zvídavé" (metoda, ověření, proč se čísla změnila, jistota trendu); kap. 3 a 5 podrobnosti do rozbalovacích částí / poznámky; "Jak to číst" výchozí zavřené. Sezónní rámeček: září-březen +121 mm, duben-srpen -188 mm. Věta "Tak to šlo od roku 2015" vypuštěna.

### Další kroky (pořadí)

0a. Validace s daty Kyjovky nad nádrží (denní průtoky a měsíční maxima jsou v `data/hydro/`): porovnat epizody s SCS-CN pro povodí nad nádrží; pozor, toto povodí leží mimo území modelu (nad hrází).
0b. Pravidlo "laik / zvídavý" projít i v ostatních záložkách (Můj pozemek krok 3-5, Celé území, Katalog) a v dolní části Jak bylo ("Více o tématu"); přepínač Stručně / Podrobně zatím není.
0c. Prameny: zjistit u ČHMÚ, zda se u PB0425 neměnilo jímání nebo způsob měření (přechod týdenní -> denní 2022); dohledat podmínky užití otevřených dat hydrologie. V březnu 2027 znovu `hydro.yml` + `build_hydro.py`.
0. Ze zpětné vazby zbývá: režim Stručně / Podrobně; widgety pro web města (iframe, až po vyjasnění podmínek dat ČHMÚ a PMO); výpar Penman-Monteith vedle Hargreavese a měřená půdní vlhkost (Intersucho / čidlo u školy).
1. Zkouška s lidmi: Můj pozemek (krok 1, upozornění na přívalovou vodu, krok 4), Celé území kap. 3 a mapa eroze (čitelnost nad podkladem ZTM), hráz v0.3.
2. "Co dělat při vedru" (H01, H02): chladná místa, pitná voda, plán města - údaje ověřit online nebo dodá uživatel.
3. Kontakt / zpětná vazba z aplikace (bez osobních údajů, úložiště mimo Pages chybí).
4. Validace: žádost Povodí Moravy (srážkoměr VD, přítok/odtok VD, měrná křivka pod přehradou), porovnání s epizodami u Kachníku (`docs/MERENI.md`).
5. Transformace vlny poldrem; tůň/nádrž u potoka přes `Jadro.nadrz` v Můj pozemek.
6. Rešerše "Život a voda v krajině" (biodiverzita).
7. Mobil dál: ořez rastrů na území modelu, hrubší akumulace (`09_balicek_web.py` na PC + `.bat`); po jeho běhu zase překomprimovat PNG (oxipng bez změny typu barev).
8. Deprese z `deprese.tif` po filtru (hladina VN, zářezy).
9. Krátké úhrny ČSN 75 9010 pro Koryčany (teď Brno); podmínky otevřených dat ČHMÚ do `VRSTVY.md`.
10. Fáze 5: rozhraní škola/expert, formulář měření.
11. Revitalizace toků (T02/T04): opevněné úseky Stříbrníku a Kyjovky, meliorační kanály v lesích nad nádrží.
12. Březen 2027: znovu spustit workflow `normaly.yml` (ročník 2026).

### Čeká na uživatele

- Lokální čísla ClimRisk pro k. ú. Koryčany; místní fotky se souhlasem autorů.
- Podklady: NOO 2026 (XLSX), platné SPPK, vodní zákon § 15b, 17, 46, 47, 55 (e-Sbírka), text ČSN 75 9010.
- Rozhodnutí o `stav.html` (čísla natvrdo, stav k 27. 10.): aktualizovat, generovat, nebo nahradit odkazem na O modelu.

### Platná rozhodnutí

Data a území
- Území: hráz VN Koryčany nahoře, jez před Mouchnicemi dole, 17,7 km². Budovy jen obec Koryčany, parcely i k. ú. Mouchnice.
- Rozlišení 5 m; rastry pro web v mřížce S-JTSK, převod polynomem z `rastr.json`.
- HSP: VÚMOP 2026 (CC BY-NC) > BPEJ (Janeček 2012 tab. 2.2) > nejbližší; B/D = D.
- Toky ČÚZK HY-NET; vypálení toků jen pro směr odtoku hráze, jinak nevypálený terén.
- Katastr bez vlastníků, LV, adres, č.p. a ID. Hydrologie čistě numpy/scipy, bez whitebox/pysheds/QGIS.

Výpočty
- SCS-CN (Janeček 2012, IPS II, Ia = 0,2 S), urbánní TR-55, odtok po buňkách a součet; návrhový déšť Kavka a kol. 2023 s vážením CN2/CN3 podle qAPI.
- Zeleň pozemku SCS-CN bez sklonu; střechy a zpevněné plochy součinitel ČSN s počáteční ztrátou 1 mm.
- Nádrže v0.3: hráz jen na toku ČÚZK; povodí pod 0,25 km² = tůň v údolnici jako rozsah; vodní dílo/TBD jen jako informace.
- Přítok shora: povodí parcel zpětným D8 bez parcel; informace od 500 m², upozornění od 1 ha nebo údolnice, "potok" od 0,25 km² 🤔. Voda shora se do zadržení pozemku nesčítá.
- Jezírko T07 v Můj pozemek: 5 % zahrady (6-40 m²), 0,3 m volného prostoru 🤔, od 100 m² zahrady, potřebuje S02; v katalogu T07 s ručním hlavním číslem.
- Eroze v mapě: A = R průměr orné (65,9) × K × LS × C, P = 1; scénáře C 0,2 / 0,1 / + údolnice ≥ 1 ha a svahy ≥ 7° C 0,01; mělké půdy (Gp 2) nerozlišeny.
- ET₀ Hargreaves-Samani, v textu "možný výpar"; srážky ČHMÚ manuální -> KS Koryčany PMO -> Nemochovice, doplněné mezery označené.
- Počet RD = RÚIAN "rodinný dům" + "bydlení" = 1 076.

Rozhraní - dvě úrovně
- Každá kapitola: nahoře jedno jasné číslo a věta pro laika, podrobnosti (metoda, nejistota, p-hodnoty, kontroly) v rozbalovací části "Pro zvídavé" nebo v "Jak to číst". Platí pro vše nové.

Výpar
- Aplikace počítá ET0 metodou Penman-Monteith FAO-56 (od 15. 11. 2026); HS z teplot nadhodnocuje pro Koryčany o ~23 %. Tvrzení "výpar roste" opírat o dlouhé řady Kroměříž a Holešov (průkazné), pro Koryčany je řada 2001-2025 krátká (neprůkazné). Open-Meteo je model, jen pro srovnání.

Rozhraní
- "Vody ubývá" se opírá o měření pramenů a Kyjovky (ČHMÚ), ne o výpočet výparu; příčinu měření neurčuje a text to říká.
- Jak bylo vychází z dlouhých řad a trendů, ne z jednoho roku; letošek je jen doplněk (kap. 5). Nadpis pevný. Tvrdit jen to, co data ukazují: srážky za rok se nemění (trend p 0,59), teplota roste (+0,5 °C / 10 let, p 0,01), výpar a tropické dny jen náznak (p 0,14), velkých lijáků v místní řadě nepřibývá (p 0,69) - častější extrémy srážek uvádět jen jako výhled se zdrojem (CzechGlobe, IPCC).
- Každé číslo "za rok" nese "v průměru" a období. Svody v poměru po 25 %.
- Výchozí déšť: Můj pozemek 10 mm, Celé území 32 mm.
- Můj pozemek = průvodce 5 kroků, krok 4 hra Kapka / Louže / Tůňka / Oáza. Jezírko se nabízí i v zástavbě.
- Upozornění klidným tónem, tykání jako celá aplikace.
- Styl datové žurnalistiky, nadpisy Source Serif 4, vlastní SVG.
- Katalog: KDE + CO ŘEŠÍM, jedno číslo na kartě, bez kódů opatření v textu, dotace větou KDY-KOLIK-NA CO; "Přejít na:" je jen navigace.
- Verze a datum nikdy natvrdo. Stav v URL hash, nic se neukládá. Mapová data až v mapových záložkách.
- "Listnatý les zadrží víc vody" se nepoužívá; přínos smíšeného lesa = odolnost.

Provoz
- `index.html` a `opatreni.json` jen generovat. Licence: kód MIT, data a texty CC BY 4.0.
- PC uživatele: z cloudové relace nedostupné (složka přes Remote Control se 14. 11. nezobrazila). Po pushi uživateli připomenout `tools\aktualizuj_z_githubu.bat`; z relace běžící na PC zapisovat přímo.

### Otevřené otázky

- Kanalizace Koryčany jednotná/oddílná (klíčové pro S02, S06); kam odvádějí vodu velké střechy.
- Zpevněné plochy u domů nejsou v žádné vrstvě; meliorace (žádost SPÚ); zamokřené louky vedené jako TTP?
- Srážkoměr v povodí (škola/oddíl u Kachníku).
- Smí se data VOX a PMO použít veřejně (teď jen agregace)?
- Klimatické scénáře 2050/2090 s licencí nedohledány.
- Sdílený odkaz obsahuje čísla parcel: stačí upozornění u tlačítka?
- Aspoň dva správci repozitáře; upozornění při selhání workflow počasí.

### Platné předpoklady

- Polynom WGS84 <-> S-JTSK platí jen uvnitř rastru.
- Hranice qAPI v tab. 6 Kavka 2023 "do včetně"; tvary deště A-F z N10 platí relativně pro všechna N.
- USLE: C a P z VÚMOP 2017 a Janečka 2012, exponent m Wischmeier 💻, délka svahu z D8 se stropem 300 m.
- Nádrž mezi dešti prázdná 🤔; S06: 4 osoby, nádrž 5 m³, WC 20-30 % spotřeby 🤔.
- Ceny v EUR ponechány v EUR s rokem; `overeno_dne` u zdrojů katalogu = datum buildu.

