# STAV projektu Koryčany resilience

Aktualizováno: 15. 12. 2026. Jen to, co je potřeba pro pokračování. Pravidla a architektura: `CLAUDE.md`. Data a skripty: `docs/PIPELINE.md`. Podrobnosti, čísla z rozborů a starší rozhodnutí: `docs/STAV-HISTORIE.md` (číst cíleně; na konci je plné znění tohoto souboru před zkrácením).

## Kde jsme

Web běží na GitHub Pages, 5 záložek, zkouší se neformálně s lidmi. Slovo "nevalidováno" je od 15. 12. jen v O modelu (kap. 1), z upozornění nahoře ho uživatel vypustil. Dnes (15. 11.) po zpětné vazbě čtenáře:

- **Jak bylo** přepsáno podle dlouhých řad a měření: nadpis "Prší stejně jako před sto lety. Vody v krajině přesto ubývá.", 7 kapitol (srážky, letní žízeň a výpar, prameny a Kyjovka, horko, lijáky, letošek, výzva). Kap. 2, 3 a 5 už mají úroveň laik + rozbalovací "Pro zvídavé".
- **Výpar** se v celé aplikaci počítá metodou Penman-Monteith FAO-56 (dřív Hargreaves z teplot, nadhodnocoval o ~23 %). Denní sběr stahuje i sluneční svit.
- **Měření ČHMÚ** nově v repu: prameny u Koryčan a průtok Kyjovky (`data/hydro/`, `hydro_rocni.json`), podklady výparu (`data/vypar/`, `vypar_rocni.json`).
- **Můj pozemek:** svody v poměru 100/75/50/25/0 % do kanalizace.
- **Laik / zvídavý na celém webu** (druhá relace 15. 11.): nahoře krátká věta s jedním číslem, metody, zdroje, značky původu a tabulky pod rozbalovacím "Pro zvídavé". Hotovo v Jak bylo (kap. 1, 4, 5, výhled), Můj pozemek (kroky 2-4, dlaždice), Celé území (kap. 1-4), Katalog a O modelu (kap. 2, 3). V `main` od 16. 11.
- **Fotopruhy (16. 11.):** 10 fotek uživatele (vlastní, práva má) v `web/foto/` (WebP 1200 + 2400 px, 4:1, ~4 MB celkem, líné načítání): nahoře v každé záložce a mezi kapitolami 2-6 Historie. V šabloně značka `<!--FOTO:jméno|popis-->` v `build_dummy.py`; ořez `object-fit`, motiv drží střed. Nevyužité: `koryto-potoka`, `most-pres-vodu`.
- **Provoz:** workflow počasí a normálů se už nepotkají v konfliktu; testy jádra jdou přes `npm test` a běží samy na GitHubu (`testy.yml`).

## Další krok

Před zveřejněním (pořadí určí uživatel):
- Uživatel projde web po úpravě laik / zvídavý a řekne, kde je laická věta stále dlouhá nebo kde naopak něco chybí.
- Přepis laických textů: uživatel vyplňuje `docs/TEXTY-PRO-LAIKY_v01.xlsx` (sloupec "Nový text"); zkušební dávka (Společné, Jak bylo úvod a kap. 1) propsána 16. 11. Další řádky přenášet ručně do `build_dummy.py` / `build_opatreni.py` podle čísel řádků; čísla `{...}` brát z aktuálního kódu (srážky už po 25 letech + posledních 5 let), ne z textu tabulky. Čistá tabulka podle aktuálního webu: `tools/texty_laik_export.py` -> `docs/TEXTY-PRO-LAIKY.xlsx`.
- Vyzkoušet v prohlížeči blok "přítok shora" v Můj pozemek po úpravě textu (potřebuje vybranou parcelu, 15. 11. nezkoušeno).

## Potom (pořadí)

1. Validace: denní průtoky a měsíční maxima Kyjovky nad nádrží jsou v `data/hydro/` (povodí 19,4 km², leží nad hrází, tedy mimo území modelu); porovnat epizody s SCS-CN. Dál žádost Povodí Moravy a epizody u Kachníku (`docs/MERENI.md`).
2. Widgety pro web města (iframe; nejdřív podmínky užití dat ČHMÚ a PMO, zjistit, zda web města iframe povolí).
3. Prameny: ověřit u ČHMÚ, zda se u PB0425 neměnilo jímání (2022 přechod z týdenního na denní měření); dohledat podmínky užití otevřených dat hydrologie.
4. Zkouška s lidmi: Můj pozemek, Celé území kap. 3 a mapa eroze, hráz.
5. "Co dělat při vedru" (H01, H02), kontakt / zpětná vazba z aplikace, měřená půdní vlhkost (čidlo u školy, Intersucho jen odkazem).
6. Jádro: transformace vlny poldrem, tůň u potoka v Můj pozemek. Mobil: ořez rastrů (PC + `.bat`).
7. Fáze 5 škola/expert + formulář měření. Rešerše biodiverzity. Krátké úhrny ČSN 75 9010 pro Koryčany.
8. **Březen 2027:** znovu `normaly.yml`, `hydro.yml` + `build_hydro.py`, `vypar.yml` + `build_vypar.py` (ročník 2026).

## Čeká na uživatele

- Místní fotky; lokální čísla ClimRisk; podklady NOO 2026, SPPK, vodní zákon, ČSN 75 9010.
- Rozhodnutí o `stav.html` (čísla natvrdo k 27. 10.): aktualizovat, generovat, nebo nahradit odkazem na O modelu.
- Zítra zkontrolovat, že se datum počasí na webu posunulo (první noční běh sběru s novou metodou).

## Kontrola letošních srážek (15. 12. 2026)

- Web: 376,5 mm od 1. 1. do 13. 12. = 62 % normálu za stejné dny (610 mm). Leden až říjen (328,9 mm) sedí den po dni se soubory ČHMÚ Koryčany ✅. Od 1. 11. (47,6 mm) je to náhrada: srážkoměr Povodí Moravy a Nemochovice, ČHMÚ Koryčany ještě nedodal.
- Server Povodí Moravy (sap.pmo.cz) od 10. 12. odmítá spojení, doplňuje se z Nemochovic.
- Slabina: den, kdy srážkoměru PMO chybí i jen hodina, se bere celý z Nemochovic, i když PMO naměřil víc (26. 11.: 9,1 proti 5,0 mm; 9. 12.: 5,2 proti 3,7 mm). Letos dohromady asi -6 mm, opraví se samo po dodání dat ČHMÚ. Návrh na úpravu `12_pocasi.py` čeká na rozhodnutí uživatele.

## Platná rozhodnutí

Vzhled
- Historie (16. 11.): text i grafy v jednom sloupci 52rem (CSS proměnná `--jb-w` u `.jb-story`), sloupec vystředěný v panelu; větší mezery mezi grafy, bloky a kapitolami. Na mobilu beze změny.

Obsah a tón
- Východisko jsou dlouhé řady a trendy, ne jeden rok; letošek je doplněk. Nestranně, jen čísla z dat. Zpráva: vody ubývá, i vy můžete něco změnit, začněme doma.
- Tvrdit jen to, co data ukazují: srážky za rok se od 1921 nemění; teplota roste (+0,5 °C / 10 let, průkazně); prameny a přítok Kyjovky klesají (průkazně, příčinu měření neurčuje); výpar roste průkazně v Kroměříži a Holešově od 50. let, pro Koryčany je řada krátká; velkých lijáků v místní řadě nepřibývá - častější extrémy srážek jen jako výhled se zdrojem.
- Srážky za rok (16. 11.): hlavní číslo = průměr posledních 5 úplných let (teď 2021-2025, 655 mm), srovnání po 25 letech od 1921 (1921-1945 630, 1946-1970 650, 1971-1995 571, 1996-2020 646 mm); úseky se posouvají samy. Normál 1991-2020 zůstává základem pro srovnání letoška (% normálu, karty).
- Každé číslo "za rok" nese "v průměru" a období. Tykání, klidný tón. "Listnatý les zadrží víc vody" se nepoužívá.
- Dvě úrovně textu laik / zvídavý (viz `CLAUDE.md` kap. 2). Rozbalovací část se všude jmenuje "Pro zvídavé - ..." (`<details class="jb-cist">`, v Celém území a O modelu navíc `uz-det`). Značky původu (✅ 📄 🤔 ⏳) se v laické větě neukazují, jsou u téhož čísla v části pro zvídavé nebo v "Proč a jak". "Proč a jak" a "Kde to funguje" u opatření zůstávají pod svým názvem (praktické informace, ne metoda).

Výpočty
- SCS-CN (Janeček 2012, Ia = 0,2 S), urbánní TR-55, odtok po buňkách; návrhový déšť Kavka 2023 s vážením CN2/CN3. Zeleň pozemku bez sklonu; střechy a dlažba součinitel ČSN s počáteční ztrátou 1 mm.
- Výpar: Penman-Monteith FAO-56; náhrady při chybějícím měření označené v datech (`zdroj_ET0`).
- Svody: podíl do kanalizace po 25 %, "nevím" = vše do kanalizace; bez odpojení svodů mají sud a záhon jen část střechy, která už teče na pozemek.
- Přítok shora se do zadržení pozemku nesčítá. Nádrže: hráz jen na toku ČÚZK, pod 0,25 km² tůň v údolnici. Eroze: USLE po buňkách, 3 scénáře.
- Území 17,7 km² (hráz VN - jez před Mouchnicemi), budovy jen obec Koryčany, RD 1 076.

Rozhraní a provoz
- Názvy záložek: Historie, Můj dům a pozemek, Celé území, Katalog opatření, O modelu; odkazy v textech úsporné ("v Historii", "Spočítej je pro svůj dům", "Katalog opatření →"). Upozornění nahoře bez "ne projekt" (záměr uživatele). Značka 🤔 se na webu vysvětluje jako "AI odhad" (většina odhadů je z modelu).
- Výchozí déšť: Můj pozemek 10 mm, Celé území 32 mm. Můj pozemek = průvodce 5 kroků se hrou Kapka / Louže / Tůňka / Oáza.
- Katalog: KDE + CO ŘEŠÍM, jedno číslo na kartě, bez kódů opatření v textu.
- Verze a datum nikdy natvrdo. Stav v URL hash, nic se neukládá. `index.html` a `opatreni.json` jen generovat.
- Z cloudu jsou datové servery blokované: stahuje se skriptem ve workflow spouštěném pushem do větve `claude/**`, výsledek bot commitne do téže větve.
- Do `main` se pouští po svolení uživatele; po pushi připomenout `tools\aktualizuj_z_githubu.bat`.

## Otevřené otázky

- Kanalizace jednotná / oddílná; kam odvádějí vodu velké střechy; zpevněné plochy u domů; meliorace.
- Smí se data VOX a PMO použít veřejně (teď jen agregace)? Podmínky otevřených dat ČHMÚ (klima i hydrologie) výslovně nedohledány.
- Sdílený odkaz obsahuje čísla parcel: stačí upozornění u tlačítka?
- Aspoň dva správci repozitáře; upozornění při selhání workflow počasí.

## Předpoklady

- Polynom WGS84 <-> S-JTSK platí jen uvnitř rastru. USLE: exponent m 💻, délka svahu se stropem 300 m. Nádrž mezi dešti prázdná 🤔.
- Vítr měřený v 10 m se přepočítává na 2 m; sluneční svit z nejbližší stanice, která ten den měřila. Roční průměry jen z úplných let.
