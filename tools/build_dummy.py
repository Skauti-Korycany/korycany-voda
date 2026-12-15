# -*- coding: utf-8 -*-
"""Sestaví dummy náhled rozhraní (jeden HTML soubor) ze syntetických dat + reálného opatreni.json.
Spustit z libovolné složky: python tools/build_dummy.py -> prototyp/index.html a index.html (GitHub Pages)
"""
import json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, "tools", "vendor", "leaflet-1.9.4")

OP = json.load(open(os.path.join(ROOT, "data", "opatreni.json"), encoding="utf-8"))
LEAFLET_CSS = open(os.path.join(VENDOR, "leaflet.css"), encoding="utf-8").read()
LEAFLET_JS = open(os.path.join(VENDOR, "leaflet.js"), encoding="utf-8").read()
# leaflet.css odkazuje na images/ - ikony nahradíme vlastními kruhy, odkazy vyčistíme
LEAFLET_CSS = re.sub(r"url\(images/[^)]+\)", "none", LEAFLET_CSS)

# zúžený JSON pro prohlížeč
data = {
    "meta": OP["meta"], "ciselniky": OP["ciselniky"], "konstanty": OP["konstanty"],
    "zdroje": {k: {"nazev": v["nazev"], "url": v["url"], "rok": v["rok"], "znacka": v["znacka"]} for k, v in OP["zdroje"].items()},
    "programy": OP["programy"], "nastroje": OP["nastroje"],
    "opatreni": [{k: o[k] for k in ("id","nazev","popis","misto","rozhoduje","pracnost","ucinky","meritko","kontext","kvantifikace","vhodnost","vazby","povoleni","povoleni_pozn","ceny","financovani","standardy","nedohledano","pozn_poctivost","priklady","prenositelnost","rizika","hlavni_cislo")} for o in OP["opatreni"]],
}
# skutecna data o uzemi (faze 2): budovy, CN/odtok, povodi, srazky
BUD = json.load(open(os.path.join(ROOT, "data", "budovy_info.json"), encoding="utf-8"))
CNI = json.load(open(os.path.join(ROOT, "data", "cn_info.json"), encoding="utf-8"))
SRA = json.load(open(os.path.join(ROOT, "data", "srazky_chmi.json"), encoding="utf-8"))
kor = SRA["denni"]["0-203-0-41701068002"]
data["uzemi"] = {
    "zdroj": "budovy_info.json (ČÚZK INSPIRE BU), cn_info.json (06_cn.py), srazky_chmi.json (ČHMÚ Koryčany)",
    "plocha_ha": CNI["uzemi_modelu"]["plocha_ha"], "cn_vazene": CNI["uzemi_modelu"]["cn_vazene"],
    "odtok": CNI["uzemi_modelu"]["odtok"],
    # RD + "bydleni" (1 budova), stejne jako skupina "domacnosti" v kap. 2, aby pocty v aplikaci sedely
    "rd_pocet": sum(BUD["podle_ucelu"].get(k, {}).get("pocet", 0) for k in ("rodinný dům", "bydlení")),
    "rd_strechy_m2": sum(BUD["podle_ucelu"].get(k, {}).get("plocha_strech_m2", 0) for k in ("rodinný dům", "bydlení")),
    "budov": BUD["budov_v_uzemi_modelu"], "strechy_m2": BUD["plocha_pudorysu_v_uzemi_m2"],
    "podle_povodi": BUD["podle_povodi"], "podle_ucelu": BUD["podle_ucelu"],
    "srazky": {"normal_mm": kor["normal_1991_2020_mm"], "n_lete_denni_mm": kor["n_lete_denni_mm_gumbel"], "max_denni": [(x["max_denni_datum"], x["max_denni_mm"]) for x in sorted(kor["rocni"].values(), key=lambda x: -x["max_denni_mm"])[:3]], "mesicni_mm": kor["normal_mesicni_mm"]},
}
NS = json.load(open(os.path.join(ROOT, "data", "navrhove_srazky.json"), encoding="utf-8"))
data["navrhove"] = {"uhrny_6h_mm": NS["uhrny_6h_mm"], "podil_tvaru_pct": NS["podil_tvaru_pct"], "qAPI": NS["qAPI"], "tvary_popis": NS["tvary_popis"]}
data["srazky_hist"] = kor.get("histogram_denni_1991_2020")   # None, dokud 07_srazky_chmi.py nebezi znovu
CNT = json.load(open(os.path.join(ROOT, "data", "cn_tabulka.json"), encoding="utf-8"))
data["cn_tabulka"] = {k: {"nazev": v["nazev"], "vychozi": v["vychozi"], "varianty": {n: x["cn"] for n, x in v["varianty"].items()}} for k, v in CNT["tridy"].items()}
# pocasi "Jak bylo" (12_pocasi.py + 13_normaly_pocasi.py); zhustene: den -> [P, zdrojP, T, Tmin, Tmax, ET0]
POC = json.load(open(os.path.join(ROOT, "data", "pocasi", "denni.json"), encoding="utf-8"))
NRM = json.load(open(os.path.join(ROOT, "data", "pocasi", "normaly.json"), encoding="utf-8"))
ZDR_P = {"chmu_korycany": "K", "pmo_korycany": "P", "chmu_nemochovice": "N", None: ""}
data["pocasi"] = {
    "vytvoreno": POC["vytvoreno"], "stanice": POC["stanice"], "metoda": POC["metoda"],
    "dny": {d: [v.get("P"), ZDR_P.get(v.get("zdroj_P"), ""), v.get("T"), v.get("Tmin"), v.get("Tmax"), v.get("ET0")] for d, v in POC["dny"].items()},
    "normaly": {"obdobi": NRM["obdobi"], "rok": NRM["rok"], "mesic": NRM["mesic"], "rekordy": NRM["rekordy"],
                "rocniky": {r: {"P": z.get("P", {}).get("rok"), "Pm": [z.get("P", {}).get(str(m)) for m in range(1, 13)],
                                "Pmx": (z.get("P", {}).get("max_den") or [None, None])[1],
                                "T": z.get("T", {}).get("rok"), "ET0": z.get("ET0", {}).get("rok"), "bil": z.get("bil", {}).get("rok"),
                                "d30": z.get("T", {}).get("dni_nad_30"), "d0": z.get("T", {}).get("dni_pod_0"),
                                "Tx": z.get("T", {}).get("max_den"), "d35": z.get("T", {}).get("dni_nad_35"),
                                "tn": z.get("T", {}).get("tropicke_noci"), "lx": z.get("leto", {}).get("Tmax"), "dopl": z.get("dopl")} for r, z in NRM["rocniky"].items()},
                "doplneni": NRM.get("doplneni"), "top_denni": NRM.get("top_denni"),
                "leto_normal": NRM.get("leto_normal")},
}
_hp = os.path.join(ROOT, "data", "hydro_rocni.json")   # měřené prameny a průtok Kyjovky (tools/build_hydro.py)
data["hydro"] = json.load(open(_hp, encoding="utf-8")) if os.path.exists(_hp) else None
_vp = os.path.join(ROOT, "data", "vypar_rocni.json")   # výpar Penman-Monteith a kontroly (tools/build_vypar.py)
if os.path.exists(_vp):
    _v = json.load(open(_vp, encoding="utf-8"))
    data["vypar"] = {"vytvoreno": _v["vytvoreno"], "kontroly": _v["kontroly"], "kromeriz": {"roky": _v["rady"]["kromeriz_pm"], "trend": _v["trendy"]["kromeriz_pm"]},
                     "holesov": _v["trendy"]["holesov_pm_1961"], "korycany_pm": _v["trendy"]["korycany_pm"], "slozky": {k: _v["trendy"][k] for k in ("kromeriz_T", "kromeriz_H", "kromeriz_F", "holesov_SSV")}}
else:
    data["vypar"] = None
DATA_JS = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

HTML = r"""<title>Voda v Koryčanech</title>
<meta name="description" content="__POPIS__">
<meta property="og:type" content="website">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="Voda v Koryčanech">
<meta property="og:title" content="Voda v Koryčanech: kolik vody ti uteče při dešti?">
<meta property="og:description" content="__POPIS__">
<meta property="og:url" content="https://skauti-korycany.github.io/korycany-voda/">
<meta property="og:image" content="https://skauti-korycany.github.io/korycany-voda/docs/img/sdileni.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f6f8b">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M16 2C16 2 6 14 6 20a10 10 0 0 0 20 0C26 14 16 2 16 2z' fill='%231f6f8b'/%3E%3C/svg%3E">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: mapa nahoře (nebo vlevo na širokém), pracovní panel pod ní; čísla v mono, nadpisy serif s charakterem. */
:root{
  --bg:#f6f3ee; --panel:#ffffff; --fg:#1f2a2e; --muted:#5c6b70; --line:#d8d2c7;
  --accent:#1f6f8b; --accent-ink:#ffffff; --soil:#7a5a3a; --water:#2d7fb8; --ok:#3b7a57; --warn:#b5651d; --bad:#a23b3b; --dry:#b8923a; --hot:#6b1d4a;
  --chip:#e9e4da; --mark:#eef4f7; --soilbg:#e8dccb; --water-l:#9fc5e3;
  --f-display:"Source Serif 4", Georgia, "Times New Roman", serif;
  --f-body:"IBM Plex Sans", "Segoe UI", Arial, sans-serif;
  --f-mono:"IBM Plex Mono", Consolas, monospace;
}
@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){
  --bg:#171c1f; --panel:#1f2629; --fg:#e8e4dc; --muted:#a3adb1; --line:#36414a;
  --accent:#5aa9c9; --accent-ink:#0f1a1f; --soil:#c49a6c; --water:#6fb3e0; --ok:#7fc39a; --warn:#e0a060; --bad:#e08080; --dry:#d4b26a; --hot:#f07ac0;
  --chip:#2b353a; --mark:#1b2a31; --soilbg:#3a3229; --water-l:#2f5f80; color-scheme:dark } }
:root[data-theme="dark"]{
  --bg:#171c1f; --panel:#1f2629; --fg:#e8e4dc; --muted:#a3adb1; --line:#36414a;
  --accent:#5aa9c9; --accent-ink:#0f1a1f; --soil:#c49a6c; --water:#6fb3e0; --ok:#7fc39a; --warn:#e0a060; --bad:#e08080; --dry:#d4b26a; --hot:#f07ac0;
  --chip:#2b353a; --mark:#1b2a31; --soilbg:#3a3229; --water-l:#2f5f80; color-scheme:dark }
html,body{height:100%}
body{background:var(--bg);color:var(--fg);font-family:var(--f-body);font-size:15px;line-height:1.45;margin:0}
*{box-sizing:border-box}
h1,h2,h3{font-family:var(--f-display);font-weight:600;letter-spacing:-.01em;text-wrap:balance;margin:0}
h1{font-size:1.5rem} h2{font-size:1.2rem} h3{font-size:1.05rem}
.num{font-family:var(--f-mono);font-variant-numeric:tabular-nums}
header.top{display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:baseline;padding-block:.7rem;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));border-bottom:1px solid var(--line);background:var(--panel)}
header.top .tag{font-size:.75rem;color:var(--muted);letter-spacing:.06em;text-transform:uppercase}
nav.tabs{display:flex;gap:.25rem;flex-wrap:wrap;margin-left:auto}
nav.tabs button{background:none;border:1px solid var(--line);color:var(--fg);padding:.35rem .7rem;border-radius:999px;cursor:pointer;font:inherit;font-size:.9rem}
nav.tabs button[aria-selected="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
nav.tabs button:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.banner{font-size:.8rem;color:var(--muted);padding:.4rem 0;border-bottom:1px dashed var(--line);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
main{padding-block:1rem 2rem;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));max-width:1200px;margin:0 auto}
.grid{display:grid;grid-template-columns:1fr;gap:1rem}
@media(min-width:900px){.grid.two{grid-template-columns:minmax(0,5fr) minmax(0,7fr)}}
.grid>*{min-width:0}
#map{height:340px;border:1px solid var(--line);border-radius:6px;background:#dfe7ea}
@media(min-width:900px){#map{height:520px}}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:.9rem 1rem}
.panel+.panel{margin-top:1rem}
.kv{display:grid;grid-template-columns:auto 1fr;gap:.25rem .8rem;font-size:.92rem}
.kv dt{color:var(--muted)} .kv dd{margin:0}
label.f{display:grid;gap:.2rem;font-size:.85rem;color:var(--muted)}
label.f input,label.f select{font:inherit;font-size:.95rem;color:var(--fg);background:var(--bg);border:1px solid var(--line);border-radius:4px;padding:.35rem .5rem;width:100%}
.inputs{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:.6rem}
.step{margin-top:1rem}
.eyebrow{font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
table.flow{width:100%;border-collapse:collapse;font-size:.92rem;margin-top:.5rem}
table.flow th,table.flow td{text-align:left;padding:.3rem .4rem;border-bottom:1px solid var(--line)}
table.flow td.num,table.flow th.num{text-align:right}
table.flow tr.total td{font-weight:600}
#tab-uzemi table.flow{display:block;overflow-x:auto;max-width:100%}
.cards>*{min-width:0} .card{overflow-wrap:anywhere}
.card .meta .chip{max-width:100%;white-space:normal;min-width:0}
.bars{display:grid;gap:.35rem;margin-top:.6rem}
.bar{display:grid;grid-template-columns:7.5rem 1fr 4.5rem;align-items:center;gap:.5rem;font-size:.85rem}
.bar .track{height:14px;background:var(--chip);border-radius:3px;overflow:hidden;display:flex}
.bar .track i{display:block;height:100%}
.bar .track .away{background:var(--bad)} .bar .track .kept{background:var(--water)}
.legend{font-size:.8rem;color:var(--muted);display:flex;gap:1rem;flex-wrap:wrap}
.legend b{display:inline-block;width:.8rem;height:.8rem;border-radius:2px;vertical-align:-1px;margin-right:.3rem}
.cards{display:grid;gap:.6rem;margin-top:.6rem}
.card{border:1px solid var(--line);border-radius:6px;padding:.7rem .8rem;background:var(--panel)}
.card.on{border-color:var(--accent);background:var(--mark)}
.card header{display:flex;gap:.6rem;align-items:flex-start}
.card header input{margin-top:.3rem;width:1.1rem;height:1.1rem;flex:none}
.card header .t{flex:1;min-width:0}
.card header .t b{font-weight:600}
.card .meta{display:flex;flex-wrap:wrap;gap:.3rem .5rem;font-size:.78rem;color:var(--muted);margin-top:.25rem}
.chip{background:var(--chip);border-radius:999px;padding:.05rem .5rem;white-space:nowrap}
.chip.id{font-family:var(--f-mono)}
.card .eff{font-size:.9rem;margin-top:.4rem}
.card .eff .num{font-weight:500}
.card details{margin-top:.4rem;font-size:.85rem}
.card details summary{cursor:pointer;color:var(--accent)}
.card details ul{margin:.3rem 0 0;padding-left:1.1rem}
.card details.kde summary{font-weight:500}
.card details.kde li{margin-bottom:.25rem}
.card details.kde .note{margin-top:.35rem}
.mark{font-size:.75rem;vertical-align:1px}
.note{font-size:.85rem;color:var(--muted)}
.callout{border-left:3px solid var(--warn);padding:.5rem .8rem;background:var(--mark);border-radius:0 6px 6px 0;font-size:.92rem;margin-top:.8rem}
.callout.ok{border-left-color:var(--ok)}
.motiv{margin-top:1rem;padding:1rem 1.1rem;border-radius:8px;background:var(--water);color:#fff;font-size:1rem}
.motiv p{margin:.35rem 0}
.motiv .mot-h{font-family:var(--f-display);font-size:1.25rem;font-weight:700}
.motiv .mot-a{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.6rem}
.motiv .mot-a a{background:#fff;color:var(--water);font-weight:600;text-decoration:none;padding:.4rem .8rem;border-radius:999px}
.motiv .mot-a a:hover,.motiv .mot-a a:focus-visible{outline:2px solid #fff;outline-offset:2px}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .motiv{color:#0f1a1f} :root:not([data-theme="light"]) .motiv .mot-a a{background:#0f1a1f}}
.unfit{margin-top:.8rem;font-size:.88rem}
.unfit li{margin:.15rem 0}
.big{font-family:var(--f-display);font-size:2rem;font-weight:700;line-height:1.1}
.sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.8rem;margin-top:.6rem}
.sum .box{border-top:2px solid var(--water);padding-top:.4rem}
.sum .box small{display:block;color:var(--muted);font-size:.78rem}
input[type=range]{width:100%}
.filters{display:flex;flex-wrap:wrap;gap:.4rem;margin:.6rem 0}
.kde{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:.5rem;margin:.6rem 0}
.kde button{font:inherit;border:1px solid var(--line);background:var(--panel);color:var(--fg);border-radius:10px;padding:.6rem .5rem;cursor:pointer;min-height:56px;line-height:1.2}
.kde button b{display:block;font-size:1rem}.kde button span{font-size:.78rem;color:var(--muted)}
.kde button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}.kde button[aria-pressed="true"] span{color:var(--accent-ink);opacity:.85}
.co{display:flex;flex-wrap:wrap;gap:.4rem;margin:.4rem 0 .6rem}
.co button{font:inherit;font-size:.9rem;border:1px solid var(--line);background:var(--panel);color:var(--fg);border-radius:999px;padding:.35rem .8rem;cursor:pointer;min-height:40px}
.co button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.card .one{font-size:.95rem;margin-top:.35rem}.card .one b{font-weight:600}
.card .pr{font-size:.7rem;color:var(--muted);margin-left:.5rem;letter-spacing:.1em;vertical-align:middle;cursor:help}
.card .zivot{font-size:.8rem;color:var(--ok);margin-top:.25rem}
.filters button{font:inherit;font-size:.82rem;border:1px solid var(--line);background:var(--panel);color:var(--fg);border-radius:999px;padding:.2rem .6rem;cursor:pointer}
.filters button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.src{font-size:.8rem;color:var(--muted)} .src a{color:var(--accent)}
.hidden-tab{display:none}
/* fotopruhy (fotky Tomáš Papež, web/foto, zdroj 2400x600 = 4:1; ořez object-fit, motiv drží střed) */
.foto-pas{margin:0 0 1rem;border-radius:12px;overflow:hidden;background:var(--line)}
.foto-pas img{display:block;width:100%;height:clamp(110px,16.7vw,200px);object-fit:cover;object-position:50% 50%}
.jb-story>.foto-pas{margin:1.8rem 0 .4rem}
.jb-story>.foto-pas img{height:clamp(90px,15vw,140px)}
@media(max-width:599px){ .pz>.foto-pas img{height:80px} }
/* Jak bylo */
.jb-story{display:flex;flex-direction:column}
.jb-hero{max-width:46rem;display:flex;flex-direction:column;gap:.6rem;margin:.4rem 0 .2rem}
.jb-kicker,.jb-eyebrow{font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);font-weight:600}
.jb-eyebrow{color:var(--soil)}
.jb-title{font-family:var(--f-display);font-size:clamp(1.8rem,4.5vw,2.8rem);line-height:1.1;margin:0}
.jb-lede{font-size:1.12rem;line-height:1.55;margin:0}
.jb-key{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.7rem;margin:1rem 0 .6rem}
.jb-k{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:.8rem 1rem;display:grid;gap:.25rem;font-size:.92rem}
.jb-k .num{font-size:2rem;font-weight:500}
h3.jb-ch{font-family:var(--f-display);font-size:1.55rem;margin:2.2rem 0 .3rem}
.jb-p{font-size:1.04rem;line-height:1.6;max-width:46rem;margin:.2rem 0 .3rem}
.jb-box{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:1.1rem 1.2rem;margin:1.6rem 0 .4rem}
.jb-box h4{font-family:var(--f-display);font-size:1.3rem;margin:.2rem 0 .4rem}
.jb-split{display:flex;flex-wrap:wrap;gap:1.2rem;align-items:center}
.jb-split .jb-box-t{flex:1 1 280px} .jb-split .jb-box-t p{margin:.3rem 0;line-height:1.55}
.jb-split svg.il{flex:1 1 360px;max-width:560px}
.jb-3{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem;margin-top:.8rem}
.jb-3>div{display:flex;flex-direction:column;gap:.35rem} .jb-3 p{margin:0;font-size:.95rem;line-height:1.5}
.jb-facts{border-top:1px solid var(--line);padding-top:.9rem;margin-top:1rem}
svg.il{width:100%;height:auto;display:block}
.il .soilbg{fill:var(--soilbg)} .il .soil{stroke:var(--soil)} .il .cloud{fill:var(--chip)} .il .rain{stroke:var(--water)}
.il .sunf{fill:var(--warn)} .il .sun{stroke:var(--warn)} .il .house{fill:var(--panel);stroke:var(--fg)} .il .ln{stroke:var(--fg)}
.il .bad{stroke:var(--bad)} .il .badt{fill:var(--bad)} .il .wfill{fill:var(--water-l)} .il .wf2{fill:var(--water)}
.il .plant{stroke:var(--ok)} .il .dry{stroke:var(--dry)} .il .tree{fill:var(--ok)} .il .trunk{stroke:var(--soil)} .il .door{fill:var(--chip)}
.il text{fill:var(--fg);font-family:var(--f-body);font-size:16px} .il .il-big text{font-size:22px;font-weight:500}
.il .num-b circle{fill:var(--accent)} .il .num-t text{fill:var(--accent-ink);font-weight:600;font-size:15px}
.jb-lijak{display:grid;gap:.45rem;max-width:40rem;margin:.6rem 0 .3rem}
.jb-bar{display:grid;grid-template-columns:7rem minmax(0,1fr) 4.5rem;gap:.6rem;align-items:center;font-size:.95rem}
.jb-bar .b{height:16px;background:var(--chip);border-radius:3px;overflow:hidden} .jb-bar .b i{display:block;height:100%;background:var(--water)}
.jb-bar .num{text-align:right}
.jb-cta{display:flex;flex-wrap:wrap;gap:1.2rem;align-items:center;margin:2rem 0 1rem;padding:1.2rem;border-radius:14px;background:var(--accent);color:var(--accent-ink)}
.jb-cta-t{flex:1 1 300px} .jb-cta h3{font-family:var(--f-display);font-size:1.5rem;margin:0 0 .4rem;color:inherit} .jb-cta p{margin:.3rem 0;line-height:1.55}
.jb-cta .mot-a{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.7rem}
.jb-cta .mot-a a{background:var(--panel);color:var(--accent);font-weight:600;text-decoration:none;padding:.55rem .95rem;border-radius:999px;min-height:44px;box-sizing:border-box;display:inline-flex;align-items:center}
.jb-cta svg.il{flex:1 1 320px;max-width:520px;background:var(--bg);border-radius:12px}
details.jb-cist{margin-top:1rem;border-top:1px solid var(--line);padding-top:.5rem} details.jb-cist summary{cursor:pointer;min-height:40px;display:flex;align-items:center;gap:.3rem} details.jb-cist p{line-height:1.55}
.jb-zdroj{font-size:.8rem;color:var(--muted);margin:.25rem 0 0;max-width:46rem}
/* Cele uzemi ve stylu Jak bylo (25. 10. 2026): kapitoly, obsah, jeden vyber deste, opatreni slovy */
.uz-obsah{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:.6rem;margin:1.2rem 0 .8rem}
.uz-obsah a{display:grid;grid-template-columns:auto 1fr;column-gap:.6rem;row-gap:.1rem;align-items:center;text-decoration:none;color:var(--fg);border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:.65rem .8rem;min-height:56px}
.uz-obsah a:hover,.uz-obsah a:focus-visible{border-color:var(--accent)}
.uz-obsah .n{grid-row:1/3;width:1.9rem;height:1.9rem;border-radius:50%;background:var(--accent);color:var(--accent-ink);display:grid;place-items:center;font-weight:600}
.uz-obsah b{font-size:1rem;line-height:1.2} .uz-obsah small{font-size:.8rem;color:var(--muted);line-height:1.25}
.uz-dest{position:sticky;top:0;z-index:1050;display:flex;align-items:center;gap:.6rem;background:var(--bg);border-bottom:1px solid var(--line);padding:.45rem 0;margin:0 0 .4rem}
.uz-dest-t{font-size:.85rem;font-weight:600;white-space:nowrap}
.uz-dest-c{display:flex;gap:.35rem;overflow-x:auto;padding:2px;scrollbar-width:thin}
.uz-dest-c button{font:inherit;font-size:.85rem;white-space:nowrap;min-height:40px;padding:.3rem .75rem;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--fg);cursor:pointer}
.uz-dest-c button small{color:var(--muted);margin-left:.15rem}
.uz-dest-c button[aria-pressed="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)} .uz-dest-c button[aria-pressed="true"] small{color:inherit;opacity:.85}
@media(max-width:599px){ .uz-dest-t{display:none} }
.uz-ch{scroll-margin-top:62px}
.uz-ch+.uz-ch{border-top:1px solid var(--line);margin-top:2.4rem;padding-top:1.2rem}
.uz-ch>.jb-kicker{margin-top:1rem;display:block}
.uz-ch h3.jb-ch{margin-top:.2rem}
.uz .jb-box{margin:1rem 0 .4rem}
.uz .jb-box>.jb-kicker{display:block;margin-bottom:.2rem}
.uz-rng{display:grid;gap:.2rem;margin:.7rem 0;font-size:.95rem}
.uz-rng input{width:100%;accent-color:var(--accent);min-height:28px}
.uz-chk{display:flex;gap:.6rem;align-items:flex-start;margin:.7rem 0;font-size:.95rem;cursor:pointer}
.uz-chk input{width:1.25rem;height:1.25rem;margin:.1rem 0 0;flex:none;accent-color:var(--accent)}
.uz-q{font-weight:600;font-size:.92rem;margin:.9rem 0 .35rem}
.uz-pack{display:flex;flex-wrap:wrap;gap:.45rem}
.uz-pack button{display:flex;align-items:center;gap:.5rem;font:inherit;font-size:.92rem;min-height:50px;padding:.3rem .8rem .3rem .35rem;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--fg);cursor:pointer;text-align:left}
.uz-pack .ico{width:40px;height:40px;border-radius:9px;background:var(--chip);display:grid;place-items:center;flex:none} .uz-pack .ico svg{width:32px;height:32px}
.uz-pack button[aria-pressed="true"]{border-color:var(--water);box-shadow:inset 0 0 0 1px var(--water);background:var(--mark);font-weight:600}
.uz-pack button[aria-pressed="true"] .ico{background:var(--panel)}
.uz-2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:.8rem}
.uz-2 .jb-box{margin:.2rem 0 0} .uz-2 p{margin:.2rem 0 0;line-height:1.5}
.uz-limit{border-top:4px solid var(--warn)} .uz-plus{border-top:4px solid var(--ok)}
.uz-tw{overflow-x:auto}
#tab-uzemi .uz-tw table.flow{display:table;min-width:540px}
.uz-bars{display:grid;gap:.5rem;margin-top:.5rem}
.uz-bar{display:grid;grid-template-columns:minmax(9rem,15rem) minmax(0,1fr) 5rem;gap:.6rem;align-items:center;font-size:.92rem}
.uz-bar .b{height:16px;background:var(--chip);border-radius:3px;overflow:hidden} .uz-bar .b i{display:block;height:100%;background:var(--water)}
.uz-bar small{color:var(--muted);white-space:nowrap} .uz-bar .num{text-align:right}
.uz-bar-t{border-top:1px solid var(--line);padding-top:.4rem}
@media(max-width:599px){ .uz-bar{grid-template-columns:minmax(0,1fr) 4.6rem;row-gap:.2rem} .uz-bar .b{grid-column:1/-1;grid-row:2} }
.uz-h4{font-family:var(--f-display);font-size:1.25rem;margin:1.6rem 0 .5rem}
.uz-kdo{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:.7rem}
.uz-kdo>div{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:.8rem .9rem;display:grid;gap:.25rem;align-content:start}
.uz-kdo b{font-size:1rem} .uz-kdo .v{font-size:.85rem;color:var(--muted)} .uz-kdo ul{margin:.2rem 0 0;padding-left:1.1rem;font-size:.9rem;line-height:1.4} .uz-kdo li{margin:.15rem 0}
.uz-go{color:var(--accent);font-weight:600;font-size:.9rem;margin-top:.3rem}
.uz-cn-t{margin:.2rem 0 .3rem;line-height:1.5;max-width:46rem}
svg.uz-cn{width:100%;max-width:760px;height:auto;display:block;margin:.3rem 0}
.uz-cn text{fill:var(--fg);font-family:var(--f-body);font-size:13px;font-weight:500} .uz-cn .ax{stroke:var(--line)} .uz-cn text.t{fill:var(--muted);font-size:11px;font-weight:400}
.uz-map{border:1px solid var(--line);border-radius:14px;overflow:hidden;margin-top:.8rem;background:#dfe7ea}
.uz-map #dam-map,.uz-map #er-map{height:400px}
@media(max-width:599px){ .uz-map #dam-map,.uz-map #er-map{height:320px} }
.er-sc{flex-wrap:wrap;overflow:visible;margin:.3rem 0}
.er-leg{display:flex;flex-wrap:wrap;gap:.35rem .9rem;margin:.5rem 0 .2rem;font-size:.85rem} .er-leg span{display:inline-flex;align-items:center;gap:.35rem}
.er-leg i{display:inline-block;width:14px;height:14px;border-radius:3px}
#h-out .sum{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.7rem}
#h-out .sum>div{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:.8rem 1rem}
.uz-bobr{border-left:4px solid var(--ok)} .uz-bobr p{margin:.2rem 0 0;line-height:1.5}
.uz-ctx{display:grid;gap:.7rem;margin-top:.8rem}
.uz-ctx .card{border-radius:14px;padding:.9rem 1rem}
.uz .callout{border:1px solid var(--line);border-left:4px solid var(--warn);border-radius:12px;padding:.7rem .9rem}
.uz .callout.ok{border-left-color:var(--ok)}
details.uz-det{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:.1rem 1rem;margin-top:1.2rem}
details.uz-det>summary{cursor:pointer;min-height:48px;display:flex;align-items:center;gap:.55rem;list-style:none}
details.uz-det>summary::-webkit-details-marker{display:none}
details.uz-det>summary::before{content:"+";font-size:1.3rem;line-height:1;color:var(--accent);width:1.1rem;text-align:center;transition:transform .15s}
details.uz-det[open]>summary::before{transform:rotate(45deg)}
details.uz-det[open]{padding-bottom:.9rem}
.uz-bar-t span:nth-child(2){visibility:hidden}
@media(max-width:599px){ .uz-bar-t span:nth-child(2){display:none} .uz-obsah{grid-template-columns:1fr;gap:.4rem} .uz-obsah a{min-height:46px;padding:.45rem .7rem} .uz-obsah .n{grid-row:auto;width:1.6rem;height:1.6rem;font-size:.85rem} .uz-obsah small{display:none} }
.uz-ctx-t{font-size:1.05rem;display:block} .uz-ctx-p{margin:.35rem 0;line-height:1.5;font-size:.95rem} .uz-ctx-h{margin:.3rem 0 .5rem;font-size:.92rem}
.uz-ctx details.kde{margin-top:.5rem}
/* Katalog ve stylu Jak bylo a Můj pozemek (25. 10. 2026) */
.kat .jb-box{margin:1rem 0 .4rem}
.kt-filtr>.jb-kicker{display:block;margin:.2rem 0 .1rem}
.kt-filtr .co{margin-bottom:.2rem}
.kt-count{margin:.5rem 0 0;font-size:.95rem}
.kt-count .linkbtn{margin-left:.5rem}
.kt-n{margin:.6rem 0 .2rem}
.kt-obsah{display:flex;flex-wrap:wrap;gap:.35rem;margin:.8rem 0 .2rem}
.kt-obsah a{font-size:.85rem;text-decoration:none;color:var(--fg);border:1px solid var(--line);border-radius:999px;background:var(--panel);padding:.35rem .75rem;min-height:36px;display:inline-flex;align-items:center;gap:.3rem}
.kt-obsah a:hover,.kt-obsah a:focus-visible{border-color:var(--accent)} .kt-obsah small{color:var(--muted)}
.kt-sk{scroll-margin-top:12px}
.kt-sk h3.t-h{font-family:var(--f-display);font-size:1.35rem;margin:1.8rem 0 .6rem;padding-top:1rem;border-top:1px solid var(--line)}
.kt-tiles{grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}
.kt .tile-h{cursor:default;grid-template-columns:52px 1fr}
.kt .kt-pod{font-size:.8rem;color:var(--muted);line-height:1.3}
.kt .kt-one{font-size:.92rem;line-height:1.35}
.kt .tags .z{color:var(--ok);font-weight:600}
.kt-go{display:inline-block;margin:0 .8rem .7rem calc(52px + 1.3rem);color:var(--accent);font-weight:600;font-size:.9rem}
@media(max-width:600px){ .kt-go{margin-left:.8rem} }
.kt details.kde{display:block;margin:0}
.kt>details>summary{min-height:30px;display:list-item}
.tile.kt>details{padding-bottom:.15rem} .tile.kt>details:last-of-type{padding-bottom:.6rem}
.kt-vic{font:inherit;font-weight:600;color:var(--accent);background:var(--panel);border:1px solid var(--line);border-radius:999px;min-height:44px;padding:.4rem 1rem;margin-top:.7rem;cursor:pointer}
.kt-vic:hover,.kt-vic:focus-visible{border-color:var(--accent)}
.kt details ul{margin:.3rem 0 .2rem;padding-left:1.1rem} .kt details li{margin:.2rem 0;line-height:1.4}
/* O modelu ve stylu ostatnich stranek (25. 10. 2026) */
.om-stav{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:.8rem;margin-top:1rem}
.om-s{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:.9rem 1rem;border-top:4px solid var(--line)}
.om-s.ok{border-top-color:var(--ok)} .om-s.wip{border-top-color:var(--warn)} .om-s.no{border-top-color:var(--bad)}
.om-s ul{margin:.3rem 0 0;padding-left:1.1rem;font-size:.93rem;line-height:1.45} .om-s li{margin:.35rem 0}
.om-met{margin-top:1rem}
.om-zn{margin:.8rem 0 0}
.om-data td,.om-data th{vertical-align:top}
.om-pg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:.7rem}
.om-p{border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:.85rem 1rem;display:grid;gap:.35rem;align-content:start}
.om-p p{margin:0;line-height:1.5;font-size:.94rem}
.om-p-h{display:flex;flex-wrap:wrap;gap:.3rem .6rem;align-items:baseline;justify-content:space-between}
.om-p-h a{color:var(--accent)}
.om-st{font-size:.78rem;border-radius:999px;padding:.1rem .55rem;background:var(--chip);white-space:nowrap}
.om-st.ok{background:var(--ok);color:#fff} .om-st.no{background:var(--chip);color:var(--muted)} .om-st.wip{background:var(--warn);color:#fff}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .om-st.ok,:root:not([data-theme="light"]) .om-st.wip{color:#0f1a1f}}
:root[data-theme="dark"] .om-st.ok,:root[data-theme="dark"] .om-st.wip{color:#0f1a1f}
.om .jb-box a{color:var(--accent)}
.om-neumi{line-height:1.5;max-width:46rem;padding-left:1.1rem} .om-neumi li{margin:.4rem 0}
.uz-cn-l{display:none}
@media(max-width:599px){ svg.uz-cn{display:none} .uz-cn-l{display:grid} .uz .inputs{grid-template-columns:1fr} }
.uz-cta{margin-top:2.6rem}
.jb-chart text.ann{fill:var(--fg);font-size:11px;font-weight:500;paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round}
details.jb-vice{margin-top:2rem;border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:.2rem 1.1rem}
details.jb-vice>summary{cursor:pointer;min-height:56px;display:flex;align-items:center;gap:.6rem;padding:.6rem 0;list-style:none}
details.jb-vice>summary::-webkit-details-marker{display:none}
details.jb-vice>summary::before{content:"+";font-size:1.4rem;line-height:1;color:var(--accent);width:1.2rem;text-align:center;transition:transform .15s}
details.jb-vice[open]>summary::before{transform:rotate(45deg)}
details.jb-vice>summary b{font-family:var(--f-display);font-size:1.25rem}
details.jb-vice h4{font-family:var(--f-display);font-size:1.15rem;margin:1.6rem 0 .4rem;border-top:1px solid var(--line);padding-top:1rem}
details.jb-vice[open]{padding-bottom:1rem}
.jb-head{display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:end}
.jb-head label.f{min-width:160px}
.jb-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:.8rem;margin-top:.8rem}
.jb-card{border:1px solid var(--line);border-radius:6px;padding:.7rem .8rem;background:var(--panel);border-top:3px solid var(--water)}
.jb-card.t{border-top-color:var(--warn)} .jb-card.p{border-top-color:var(--bad)} .jb-card.e{border-top-color:var(--soil)} .jb-card.b{border-top-color:var(--ok)} .jb-card.n{border-top-color:var(--accent)} .jb-card.s{border-top-color:var(--hot)}
.jb-card .big{font-size:1.7rem}
.jb-card .cmp{font-size:.85rem;margin-top:.15rem}
.jb-card .cmp b{font-weight:600}
.jb-card .cmp.plus b{color:var(--water)} .jb-card .cmp.minus b{color:var(--bad)}
.jb-card .src{margin-top:.35rem}
.jb-chart{width:100%;height:auto;margin-top:.6rem;display:block;font-family:var(--f-mono);font-size:10px}
/* Historie: jeden sloupec stejne siroky pro text i grafy, vzdusnejsi bloky (16. 11. 2026) */
.jb-story{--jb-w:52rem;align-items:center}
@media(min-width:700px){ .jb-story{padding:1.6rem 1.6rem 2rem} }
.jb-story>*{width:100%;max-width:var(--jb-w);box-sizing:border-box}
.jb-story .jb-hero,.jb-story>.jb-p,.jb-story>.jb-zdroj,.jb-story>.jb-lijak{max-width:var(--jb-w)}
.jb-story .jb-box .jb-p,.jb-story #jb-vyp-box>*{max-width:none}
.jb-story .jb-key{grid-template-columns:repeat(auto-fit,minmax(180px,1fr))}
.jb-story>.jb-p{margin:.3rem 0 .6rem}
.jb-story .legend{margin-top:.5rem;row-gap:.3rem}
.jb-story .jb-zdroj{margin-top:.4rem}
.jb-story .legend+.zoom-wrap{margin-top:1.8rem}
.jb-story #jb-vyp-box{margin-top:2.2rem;display:flex;flex-direction:column}
.jb-story #jb-vyp-box[hidden]{display:none}
.jb-story details.jb-cist{margin-top:1.4rem}
.jb-story .jb-box{margin:2.2rem 0 .4rem}
.jb-story h3.jb-ch{margin-top:3rem}
.jb-story .jb-lijak{margin:1rem 0 .5rem}
/* zvetseni grafu do okna (22. 10. 2026) */
.zoom-wrap{display:flex;flex-direction:column}
.zoom-wrap>svg.jb-chart{cursor:zoom-in}
.zoom-btn{order:-1;align-self:flex-end;margin:.4rem 0 -.3rem;font:inherit;font-size:.78rem;display:inline-flex;align-items:center;gap:.3rem;min-height:32px;padding:.2rem .55rem;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--accent);cursor:pointer;opacity:.9}
.zoom-btn:hover,.zoom-btn:focus-visible{opacity:1;border-color:var(--accent)}
.zoom-btn svg{width:14px;height:14px}
dialog.zoom{width:min(96vw,1500px);max-width:none;max-height:94vh;padding:0;border:1px solid var(--line);border-radius:14px;background:var(--panel);color:var(--fg);overflow:hidden}
dialog.zoom::backdrop{background:rgba(15,22,25,.6)}
dialog.zoom .zoom-h{display:flex;justify-content:space-between;align-items:center;gap:.8rem;padding:.7rem 1rem;border-bottom:1px solid var(--line)}
dialog.zoom .zoom-h b{font-family:var(--f-display);font-size:1.15rem}
dialog.zoom .zoom-x{font:inherit;font-size:1rem;min-width:44px;min-height:44px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--fg);cursor:pointer}
dialog.zoom .zoom-c{overflow:auto;max-height:calc(94vh - 66px);padding:.6rem 1rem 1rem}
dialog.zoom .zoom-b{overflow-x:auto}
dialog.zoom .zoom-b svg{width:100%;height:auto;min-width:860px;display:block;font-family:var(--f-mono);font-size:10px;cursor:default}
dialog.zoom .zoom-n{display:none}
@media(max-width:700px){ dialog.zoom .zoom-n{display:block} }
.jb-chart .ax{stroke:var(--line);stroke-width:1}
.jb-chart text{fill:var(--muted)}
.jb-chart .bP{fill:var(--water)} .jb-chart .bPn{fill:var(--water);opacity:.45}
.jb-chart .lT{fill:none;stroke:var(--warn);stroke-width:1.6}
.jb-chart .lE{fill:none;stroke:var(--soil);stroke-width:1.4;stroke-dasharray:3 2}
.jb-chart .lX{fill:none;stroke:var(--bad);stroke-width:1.2}
.jb-chart .thr{stroke:var(--bad);stroke-width:1;stroke-dasharray:5 3} .jb-chart .thr.s{stroke:var(--hot)}
.jb-chart text.thr-t{fill:var(--bad);font-size:9.5px;paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round} .jb-chart text.thr-t.s{fill:var(--hot)}
.legend b.ln{background:none;height:0;width:1rem;border-top:2px solid;border-radius:0;vertical-align:3px}
.jb-chart .rY{fill:var(--chip)} .jb-chart .rY.now{fill:var(--accent)} .jb-chart .rY.hi{fill:var(--water)} .jb-chart .rY.lo{fill:var(--bad)} .jb-chart .rY.dry{fill:var(--dry)}
.jb-chart .dmk{fill:var(--muted)}
.jb-chart .nrm{stroke:var(--fg);stroke-width:1;stroke-dasharray:4 3}
.jb-ext{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.4rem .8rem;font-size:.9rem;margin-top:.5rem}
.jb-ext div{display:flex;justify-content:space-between;gap:.5rem;border-bottom:1px dashed var(--line);padding:.2rem 0}
.jb-ext span:last-child{white-space:nowrap}
.jb-rank{font-size:.92rem;margin-top:.5rem}
footer{font-size:.78rem;color:var(--muted);margin-top:2rem;border-top:1px solid var(--line);padding-top:.6rem}
.leaflet-container{font:inherit}
.leaflet-container a{color:var(--accent)}
.leaflet-control-layers-toggle{width:auto!important;height:auto!important;padding:.2rem .5rem;font-size:.8rem}
.leaflet-control-layers-toggle::after{content:"vrstvy"}
.pin{width:14px;height:14px;border-radius:50%;background:var(--water);border:2px solid #fff;box-shadow:0 0 0 2px var(--water)}
@media (prefers-reduced-motion: no-preference){.card{transition:background .15s,border-color .15s}}

/* ---- Muj pozemek: pruvodce po krocich (varianta A, 21. 10. 2026) ---- */
/* Muj pozemek ve stylu Jak bylo (25. 10. 2026): hlavicka kroku, zaoblene ramecky, cislovany postup */
.pz-prog ol{list-style:none;margin:0 0 1rem;padding:0;display:flex;gap:6px}
.pz-prog li{flex:1 1 0;min-width:0}
.pz-prog button{width:100%;font:inherit;font-size:.82rem;color:var(--muted);background:none;border:0;padding:0;text-align:left;cursor:pointer;display:grid;grid-template-columns:auto minmax(0,1fr);gap:.4rem;align-items:center;min-height:44px;line-height:1.2}
.pz-prog button::before{content:"";grid-column:1/-1;height:6px;border-radius:3px;background:var(--chip)}
.pz-prog button .n{width:1.5rem;height:1.5rem;border-radius:50%;display:grid;place-items:center;font-family:var(--f-mono);font-size:.78rem;font-weight:600;border:1.5px solid var(--line);background:var(--panel)}
.pz-prog button.done::before{background:var(--accent)} .pz-prog button.done .n{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.pz-prog button[aria-current="step"]{color:var(--fg);font-weight:600} .pz-prog button[aria-current="step"]::before{background:var(--water)}
.pz-prog button[aria-current="step"] .n{background:var(--water);border-color:var(--water);color:#fff}
.pz-prog button:disabled{cursor:default;opacity:.6}
.pz-prog button:not(:disabled):hover .t{text-decoration:underline}
@media(max-width:599px){ .pz-prog li.cur{flex-grow:2.6} .pz-prog li:not(.cur) .t{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap} }
.pz-head{max-width:46rem;margin:0 0 1rem;display:grid;gap:.3rem}
.pz-head h2{font-size:clamp(1.45rem,3.4vw,2rem);line-height:1.15;margin:0}
.pz-head p{font-size:1.04rem;line-height:1.5;margin:0}
.pz-box{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:1rem 1.1rem;margin-top:1rem}
.pz-box>.jb-kicker{display:block;margin-bottom:.3rem}
.pz .callout{border:1px solid var(--line);border-left:4px solid var(--warn);border-radius:12px;padding:.7rem .9rem}
.pz .callout.ok{border-left-color:var(--ok)}
.pz .motiv{border-radius:14px;padding:1.1rem 1.2rem}
.pz-jak{list-style:none;margin:0;padding:0;display:grid;gap:.7rem}
.pz-jak li{display:grid;grid-template-columns:1.9rem 1fr;gap:.6rem;align-items:start;line-height:1.45}
.pz-jak li>span{width:1.9rem;height:1.9rem;border-radius:50%;background:var(--accent);color:var(--accent-ink);display:grid;place-items:center;font-weight:600;font-size:.9rem}
.pz-q .q .qn{display:inline-grid;place-items:center;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--chip);font-size:.8rem;margin-right:.4rem;vertical-align:1px}
.pz-grid{display:grid;grid-template-columns:1fr;gap:1rem}
.pz-grid>*{min-width:0}
.pz-ask{background:var(--mark);border-left:3px solid var(--water);border-radius:0 6px 6px 0;padding:.5rem .7rem;margin-bottom:.5rem;font-size:.95rem}
.pz-mapwrap{position:relative;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#dfe7ea}
.pz #map{height:max(300px,calc(100svh - 420px));transition:height .2s;border:0;border-radius:0}
.pz-mapcover{display:none;position:absolute;inset:0;z-index:900;width:100%;background:transparent;border:0;cursor:pointer;font:inherit;font-weight:600;color:var(--fg)}
.pz[data-step]:not([data-step="1"]) .pz-mapcover{display:flex;align-items:flex-start;justify-content:flex-end;padding:.5rem}
.pz-mapcover span{background:var(--panel);color:var(--fg);border:1px solid var(--line);border-radius:999px;padding:.3rem .7rem;font-size:.85rem;box-shadow:0 1px 4px rgba(0,0,0,.15)}
.pz-mapcover:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
.pz[data-step]:not([data-step="1"]) #map{height:120px}
.pz[data-step]:not([data-step="1"]) .leaflet-control-container,.pz[data-step]:not([data-step="1"]) #w-parc-x,.pz[data-step]:not([data-step="1"]) .pz-only1,.pz[data-step]:not([data-step="1"]) .pz-ask,.pz[data-step]:not([data-step="1"]) .pz-maphint{display:none}
.pz-sel{font-size:.9rem;margin-top:.45rem}
.pz-maphint{margin:.35rem 0 0}
.pz-info,.pz-upoz{border:1px solid var(--line);border-left:4px solid var(--water);background:var(--panel);border-radius:8px;padding:.7rem .9rem;margin:.8rem 0;line-height:1.5}
.pz-upoz{border-left-color:var(--warn)} .pz-info .note,.pz-upoz .note{margin-top:.35rem}
.linkbtn{font:inherit;background:none;border:0;padding:0;color:var(--accent);text-decoration:underline;cursor:pointer}
.pz-step{display:none}
.pz[data-step="1"] .pz-step[data-s="1"],.pz[data-step="2"] .pz-step[data-s="2"],.pz[data-step="3"] .pz-step[data-s="3"],.pz[data-step="4"] .pz-step[data-s="4"],.pz[data-step="5"] .pz-step[data-s="5"]{display:block}
.pz-step>h2{margin-bottom:.5rem}
.pz-known{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:.8rem 1rem;margin-top:.7rem}
.pz[data-step="1"] .pz-known{display:none}
.pz-known dl{margin:.3rem 0 0}
.pz-known:not(.ukaz) .note,.pz-known:not(.ukaz) .pz-det{display:none}
.pz-known .eyebrow{display:flex;gap:.6rem;align-items:baseline;justify-content:space-between}
.pz-known .eyebrow .linkbtn{text-transform:none;letter-spacing:0;font-size:.8rem}
details.pz-mini{margin-top:.3rem;font-size:.85rem} details.pz-mini>summary{cursor:pointer;color:var(--accent);min-height:36px;display:flex;align-items:center}
.pz-nav{position:sticky;bottom:0;z-index:1100;display:flex;gap:.5rem;justify-content:flex-end;background:var(--bg);border-top:1px solid var(--line);margin-top:1rem;padding-top:.6rem;padding-bottom:calc(.6rem + env(safe-area-inset-bottom,0px))}
.pz-btn{font:inherit;font-weight:600;min-height:46px;padding:.6rem 1.1rem;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--fg);cursor:pointer}
.pz-btn.pri{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.pz-btn:disabled{opacity:.45;cursor:not-allowed}
.pz[data-step="1"] #pz-back{visibility:hidden}
@media(max-width:899px){.pz-btn.pri{flex:1}}
@media(min-width:900px){
  .pz[data-step="1"] .pz-grid{grid-template-columns:minmax(0,7fr) minmax(0,4fr)}
  .pz[data-step="1"] #map{height:max(420px,calc(100vh - 400px))}
  .pz[data-step]:not([data-step="1"]) .pz-grid{grid-template-columns:minmax(0,4fr) minmax(0,8fr)}
  .pz[data-step]:not([data-step="1"]) .pz-mapcol{position:sticky;top:.5rem;align-self:start}
  .pz[data-step]:not([data-step="1"]) #map{height:260px}
}
@media (prefers-reduced-motion: reduce){.pz #map{transition:none}}
.pz-search{display:flex;gap:.4rem;margin-bottom:.4rem;flex-wrap:wrap}
.pz-search input{flex:1 1 12rem;min-width:0;font:inherit;font-size:1rem;min-height:46px;padding:.5rem .7rem;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--fg)}
.pz-search .pz-btn{padding:.5rem .8rem}
@media(max-width:599px){ .pz-search input{flex-basis:100%} .pz-search .pz-btn{flex:1 1 0} }
.pz-sug{display:grid;gap:2px;margin:-.2rem 0 .4rem;border:1px solid var(--line);border-radius:10px;background:var(--panel);overflow:hidden}
.pz-sug[hidden]{display:none}
@media(max-width:899px){ .pz[data-step="3"] .pz-known,.pz[data-step="4"] .pz-known,.pz[data-step="5"] .pz-known{display:none} }
.pz-sug button{font:inherit;text-align:left;min-height:44px;padding:.45rem .7rem;border:0;background:none;color:var(--fg);cursor:pointer}
.pz-sug button:hover,.pz-sug button:focus-visible{background:var(--mark)}
.pz-sug small{color:var(--muted)}
.pz-search-n:empty{display:none}
.pz-search-n{margin:0 0 .4rem}
.pz[data-step]:not([data-step="1"]) .pz-search,.pz[data-step]:not([data-step="1"]) .pz-sug,.pz[data-step]:not([data-step="1"]) .pz-search-n{display:none}
.pz-shared{margin-top:.6rem;font-size:.85rem}
.pz-shared input{width:100%;font:inherit;font-size:.8rem;padding:.4rem;border:1px solid var(--line);border-radius:6px;background:var(--panel);color:var(--fg)}
.pz-q{margin:.9rem 0}
#tab-uzemi.u-moje .u-prumer{display:none}
#u-zaklad button:disabled{opacity:.5;cursor:not-allowed}
.pz-q .q{font-weight:600;margin-bottom:.4rem}
.pz-q .note{margin-top:.35rem}
.pz-chips{display:flex;flex-wrap:wrap;gap:.4rem}
.pz-chip{font:inherit;font-size:.92rem;min-height:44px;padding:.5rem .8rem;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--fg);cursor:pointer;text-align:left}
.pz-chip[aria-pressed="true"]{border-color:var(--accent);background:var(--mark);box-shadow:inset 0 0 0 1px var(--accent);font-weight:600}
details.pz-more{margin-top:.8rem;border-top:1px solid var(--line);padding-top:.4rem}
details.pz-more>summary{cursor:pointer;color:var(--accent);min-height:40px;display:flex;align-items:center;font-weight:500}
details.pz-more .inputs{margin-top:.5rem}
.pz-teaser .big{color:var(--water)}
.pz-big{display:grid;gap:.35rem}
.pz-big .big{color:var(--water)}
.pz-big p{margin:0}
.pz-track{height:18px;background:var(--chip);border-radius:4px;overflow:hidden;display:flex}
.pz-track i{display:block;height:100%} .pz-track .away{background:var(--bad)} .pz-track .kept{background:var(--water)}
.pz-chosen{font-size:1rem;margin:.2rem 0 .4rem}
/* krok 4: ukazatel houby, dlazdice s obrazkem (22. 10. 2026) */
.pz-houba{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:1rem 1.1rem;margin-top:.4rem}
.pz-houba .h-top{display:flex;justify-content:space-between;align-items:flex-end;gap:.6rem}
.pz-houba .lvl{font-family:var(--f-display);font-size:1.6rem;color:var(--water)}
.pz-houba .pct{font-size:1.6rem;font-weight:500;color:var(--water)}
.pz-houba .h-bar{position:relative;height:14px;background:var(--chip);border-radius:7px;overflow:hidden;margin-top:.4rem}
.pz-houba .h-bar i{display:block;height:100%;background:var(--water);border-radius:7px}
.pz-houba .h-bar span{position:absolute;top:0;bottom:0;width:2px;background:var(--panel)}
.pz-houba .h-lv{position:relative;height:1.1rem;font-size:.72rem;color:var(--muted);margin-top:.15rem}
.pz-houba .h-lv span{position:absolute;white-space:nowrap} .pz-houba .h-lv span.on{color:var(--water);font-weight:600}
.pz-houba .h-lv span:last-child{transform:translateX(-30%)}
.pz-houba .h-txt{margin:.5rem 0 0;font-size:.95rem}
.pz-houba .h-next{margin:.35rem 0 0;font-size:.92rem}
.pz-houba .h-odz{display:flex;flex-wrap:wrap;gap:.3rem .4rem;align-items:center;margin-top:.5rem;font-size:.8rem}
.pz-houba .h-odz span:not(.note){border:1px dashed var(--line);border-radius:999px;padding:.1rem .55rem;color:var(--muted)}
.pz-houba .h-odz span.on{border:1px solid var(--ok);color:var(--ok);font-weight:600;background:var(--mark)}
.pz-houba .h-toast:empty{display:none} .pz-houba .h-toast{margin:.4rem 0 0;color:var(--accent)}
.linkbtn{font:inherit;color:var(--accent);background:none;border:0;padding:0;text-decoration:underline;cursor:pointer}
.t-h{font-size:1rem;margin:1rem 0 .4rem}
.tiles{display:grid;gap:.5rem;align-items:start;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr))}
.tile{border:1px solid var(--line);border-radius:12px;background:var(--panel);overflow:hidden}
.tile.on{border-color:var(--water);box-shadow:inset 0 0 0 1px var(--water);background:var(--mark)}
.tile-h{all:unset;box-sizing:border-box;display:grid;grid-template-columns:52px 1fr 26px;gap:.6rem;align-items:start;width:100%;padding:.65rem .7rem;cursor:pointer}
.tile-h:focus-visible{outline:2px solid var(--accent);outline-offset:-2px;border-radius:12px}
.tile .ico{width:52px;height:52px;border-radius:10px;background:var(--chip);display:grid;place-items:center;color:var(--fg)}
.tile.on .ico{background:var(--panel)}
.tile .ico svg{width:40px;height:40px}
.tile .tx{min-width:0;display:grid;gap:.2rem}
.tile .tx b{font-size:1rem;font-weight:600;line-height:1.25}
.tile .proc{font-size:.88rem;line-height:1.35}
.tile .tags{display:flex;flex-wrap:wrap;gap:.25rem .4rem;font-size:.75rem;color:var(--muted)}
.tile .tags span{white-space:nowrap} .tile .tags .w{color:var(--water);font-weight:600}
.tile .tags .pr{margin:0;font-size:.65rem}
.tile .tick{width:24px;height:24px;border-radius:50%;border:2px solid var(--line);margin-top:.1rem;display:grid;place-items:center}
.tile.on .tick{background:var(--water);border-color:var(--water)}
.tile.on .tick::after{content:"";width:6px;height:11px;border:solid var(--panel);border-width:0 2.5px 2.5px 0;transform:translateY(-1px) rotate(45deg)}
.tile>details{padding:0 .8rem .6rem calc(52px + 1.3rem);font-size:.87rem}
.tile>details>summary{cursor:pointer;color:var(--accent);min-height:28px}
.tile .tile-n{padding:0 .8rem .4rem calc(52px + 1.3rem);color:var(--warn)}
.tile .eff,.tile .one{margin-top:.35rem} .tile details details{margin-top:.4rem}
.tile details ul{margin:.3rem 0 0;padding-left:1.1rem}
.tile .zivot{font-size:.8rem;color:var(--ok);margin-top:.25rem}
@media(max-width:600px){ .tile>details,.tile .tile-n{padding-left:.8rem} }
.ico .w{fill:var(--water)} .ico .ws{stroke:var(--water)} .ico .g{stroke:var(--ok)} .ico .gf{fill:var(--ok);stroke:none} .ico .s{stroke:var(--soil)}
.ico .dot circle{fill:var(--soil);stroke:none} .ico .sun{stroke:var(--warn)} .ico .mut{stroke:var(--muted)} .ico .sh{fill:var(--muted);stroke:none;opacity:.3}
.ico .fl{fill:var(--warn);stroke:none} .ico .fl2{fill:var(--accent);stroke:none}
.pz-mini-h{display:none;align-items:center;gap:.4rem;margin-right:auto;font-size:.85rem;min-width:0}
.pz[data-step="4"] .pz-mini-h{display:flex}
.pz-nav .pz-btn{white-space:nowrap}
@media(max-width:430px){ .pz-mini-h .mb{display:none} }
.pz-mini-h b{color:var(--water)} .pz-mini-h .mb{width:clamp(40px,14vw,110px);height:8px;background:var(--chip);border-radius:4px;overflow:hidden;display:block}
.pz-mini-h .mb i{display:block;height:100%;background:var(--water)}
.pz-30 p{margin:.3rem 0;line-height:1.5}
.pz-pp h4{font-family:var(--f-display);font-size:1.2rem;margin:0 0 .2rem}
.pz-pp .bar{grid-template-columns:8.5rem 1fr 4.5rem}
@media(max-width:599px){ .pz-pp .bar{grid-template-columns:6.2rem 1fr 3.8rem} }
.unfit details>summary{cursor:pointer;min-height:40px;display:flex;align-items:center;gap:.4rem}
#summary .motiv{margin-top:0}
#summary .motiv .big{color:inherit;font-size:2.4rem}
/* hlavicka a upozorneni na telefonu na jeden radek */
details.banner>summary{cursor:pointer;list-style:none}
details.banner>summary::-webkit-details-marker{display:none}
details.banner>summary b{font-weight:600;color:var(--fg)}
details.banner>summary .more{color:var(--accent);text-decoration:underline}
details.banner[open]>summary .more{display:none}
@media(max-width:600px){
  header.top{padding-block:.45rem;gap:.3rem}
  header.top h1{font-size:1.2rem}
  header.top .tag{display:none}
  nav.tabs{flex-wrap:nowrap;overflow-x:auto;margin-left:0;width:100%;scrollbar-width:none}
  nav.tabs button{white-space:nowrap;padding:.3rem .6rem;font-size:.85rem}
}
</style>
<style>__LEAFLET_CSS__</style>

<header class="top">
  <div><h1>Voda v Koryčanech</h1><div class="tag">aneb jak udržet vodu v katastru a omezit škody; katalog v__KATV__</div></div>
  <nav class="tabs" role="tablist">
    <button role="tab" aria-selected="true" data-tab="jakbylo">Historie</button>
    <button role="tab" aria-selected="false" data-tab="pozemek">Můj dům a pozemek</button>
    <button role="tab" aria-selected="false" data-tab="uzemi">Celé území</button>
    <button role="tab" aria-selected="false" data-tab="katalog">Katalog opatření</button>
    <button role="tab" aria-selected="false" data-tab="model">O modelu</button>
  </nav>
</header>
<details class="banner"><summary><b>Zjednodušený model založený na reálných datech z Koryčan a blízkého okolí. Určeno pro osvětu.</b> <span class="more">víc</span></summary>Po kliku do mapy se sklon a půda načtou z dat (DMR 5G ČÚZK, hydrologické skupiny půd VÚMOP, v.v.i., CC BY-NC); střechy a výměry načítáme z katastru (ČÚZK) po kliknutí na parcely. Zpevněné plochy zadáváš sám. Značky: ✅ ověřený zdroj, ⏳ starší než rok, 📄 citace, 🤔 AI odhad.</details>

<main>
<!-- ======================= JAK BYLO ======================= -->
<section id="tab-jakbylo">
  <!--FOTO:oblacnost|Mraky nad Koryčany, za větvemi prosvítá slunce|eager-->
  <div class="panel jb-story">
    <div class="jb-hero">
      <div class="jb-kicker">Historie · data ČHMÚ 1921-<span id="jb-rok"></span></div>
      <h2 class="jb-title">Naprší zhruba stejně jako před sto lety, přesto krajině ubývá voda.</h2>
      <p class="jb-lede" id="jb-lede">Srážek za rok je zhruba stejně jako před sto lety. Od roku 2001 se ale otepluje, teplejší vzduch si bere víc vody a prameny v okolí slábnou. Proto dává smysl zkusit odtékající vodu na katastru Koryčan zadržet a nechat vsáknout.</p>
      <p class="note">Data se stahují automaticky čtyřikrát denně. <span id="jb-upd"></span></p>
    </div>
    <div class="jb-key" id="jb-key"></div>

    <h3 class="jb-ch">1. Kolik u nás naprší</h3>
    <p class="jb-p" id="jb-ch1"></p>
    <svg class="jb-chart" id="jb-l1" viewBox="0 0 720 220" role="img" aria-label="Roční srážky 1921-2025"></svg>
    <div class="legend"><span><b style="background:var(--chip)"></b>srážky za rok</span><span><b style="background:var(--dry)"></b>3 nejsušší roky</span><span><b style="background:var(--water)"></b>3 nejdeštivější</span><span><b class="ln" style="border-color:var(--warn)"></b>klouzavý průměr 10 let</span><span><b class="ln" style="border-color:var(--fg);border-top-style:dashed"></b>průměr 25 let</span><span><b class="ln" style="border-color:var(--accent);border-top-style:dashed"></b>průměr posledních 5 let</span><span><b style="background:var(--muted);width:.35rem;height:.35rem;border-radius:50%;vertical-align:1px"></b>tečka pod rokem: část dní doplněna z okolní stanice</span></div>
    <p class="jb-zdroj">Měření ČHMÚ v Koryčanech, letošek předběžně. Zdroj: otevřená data ČHMÚ, <a href="https://opendata.chmi.cz/meteorology/climate/historical_csv/data/daily/precipitation/dly-0-203-0-41701068002-SRA.csv" target="_blank" rel="noopener">denní srážky Koryčany od roku 1920</a> a <a href="https://opendata.chmi.cz/meteorology/climate/recent/data/daily/" target="_blank" rel="noopener">předběžná data za letošek</a>.</p>
    <details class="jb-cist"><summary><b>Pro zvídavé</b> - jak graf číst a odkud jsou data</summary><p id="jb-ch1-z"></p><p id="jb-l1-n"></p></details>

    <div class="jb-box jb-split">
      <div class="jb-box-t">
        <div class="jb-eyebrow">Vysvětlení</div>
        <h4>Kam mizí déšť</h4>
        <p id="jb-box1"></p>
        <p class="note">Možný výpar = kolik by se vypařilo z trávníku, který má vody dost. Skutečný je v suchu menší, protože není z čeho.</p>
      </div>
      <svg class="il" viewBox="0 0 560 300" role="img" aria-label="Ilustrace: déšť, možný výpar, odtok do kanálu a vsak do půdy">
        <rect class="soilbg" x="0" y="210" width="560" height="90"/><path class="soil" d="M0 210H560" stroke-width="2"/>
        <g class="cloud"><ellipse cx="120" cy="52" rx="62" ry="24"/><ellipse cx="160" cy="40" rx="42" ry="22"/><ellipse cx="86" cy="44" rx="34" ry="18"/></g>
        <g class="rain" stroke-width="2.5" stroke-linecap="round"><path d="M70 86l-6 18M100 90l-6 18M130 86l-6 18M160 90l-6 18M190 86l-6 18M85 120l-6 18M115 124l-6 18M145 120l-6 18M175 124l-6 18"/></g>
        <circle class="sunf" cx="470" cy="56" r="24"/>
        <g class="sun" stroke-width="3" stroke-linecap="round"><path d="M470 16v8M470 88v8M430 56h8M502 56h8M442 28l6 6M492 78l6 6M498 28l-6 6M448 78l-6 6"/></g>
        <g class="soil" fill="none" stroke-width="2.5" stroke-linecap="round"><path d="M360 200c-8-14 8-22 0-36s8-22 0-36"/><path d="M400 200c-8-14 8-22 0-36s8-22 0-36"/><path d="M440 200c-8-14 8-22 0-36s8-22 0-36"/><path d="M352 136l8-10 8 10M392 136l8-10 8 10M432 136l8-10 8 10"/></g>
        <path class="house" d="M220 210v-58h76v58" stroke-width="2.5"/><path class="ln" d="M208 154l50-40 50 40" fill="none" stroke-width="2.5"/>
        <path class="ln" d="M306 154v52q0 10-10 10h-40" fill="none" stroke-width="2.5"/>
        <path class="bad" d="M250 216h-60" stroke-width="3" stroke-dasharray="7 5"/><path class="bad" d="M196 210l-8 6 8 6" fill="none" stroke-width="3"/>
        <g class="rain" stroke-width="2.5" stroke-linecap="round" fill="none"><path d="M120 222v34M108 246l12 12 12-12"/><path d="M500 222v34M488 246l12 12 12-12"/></g>
        <g class="il-big"><text x="20" y="172" id="jb-il-p">naprší 633 mm</text><text x="434" y="40" text-anchor="end">mohlo by se</text><text x="434" y="66" text-anchor="end" id="jb-il-e">vypařit 858 mm</text><text x="210" y="202" text-anchor="end" class="badt">do kanálu</text><text x="20" y="292">vsak do zásoby</text><text x="548" y="292" text-anchor="end" id="jb-il-d">žízeň o 225 mm větší</text></g>
      </svg>
    </div>

    <!--FOTO:hladina-kyjovky|Slunce se odráží na hladině Kyjovky-->
    <h3 class="jb-ch">2. V létě má krajina větší žízeň, než kolik naprší</h3>
    <p class="jb-p" id="jb-ch2"></p>
    <svg class="jb-chart" id="jb-l2" viewBox="0 0 720 220" role="img" aria-label="Srážky minus výpar a možný výpar 2001-2025"></svg>
    <div class="legend"><span><b style="background:var(--ok)"></b>srážky minus výpar: voda zbyla</span><span><b style="background:var(--dry)"></b>srážky minus výpar: voda chyběla</span><span><b class="ln" style="border-color:var(--soil);border-top-style:dashed"></b>možný výpar za rok</span></div>
    <p class="jb-zdroj">Srážky Koryčany minus možný výpar (výpočet z měření ČHMÚ). Tečka pod rokem = část dní doplněna.</p>
    <div id="jb-vyp-box" hidden>
      <p class="jb-p" id="jb-vyp"></p>
      <svg class="jb-chart" id="jb-v1" viewBox="0 0 720 200" role="img" aria-label="Možný výpar v Kroměříži po letech"></svg>
      <div class="legend"><span><b style="background:var(--soil)"></b>možný výpar za rok, Kroměříž (mm)</span><span><b class="ln" style="border-color:var(--warn)"></b>klouzavý průměr 10 let</span></div>
      <p class="jb-zdroj">Výpočet z měření ČHMÚ v Kroměříži (27 km od Koryčan).</p>
    </div>
    <details class="jb-cist"><summary><b>Pro zvídavé</b> - jak výpar počítáme a čím je ověřený</summary><p id="jb-l2-n"></p><p id="jb-vyp-n"></p></details>

    <div class="jb-box">
      <div class="jb-eyebrow">Vysvětlení</div>
      <h4>Kde se ten rozdíl vezme?</h4>
      <p class="jb-p">Nikde. Víc vody, než naprší, se vypařit nemůže. Možný výpar je jen to, kolik by se vypařilo, kdyby vody bylo dost. Když v půdě dojde, rostliny zavřou průduchy a skutečný výpar klesne, až k nule. To, co v grafu chybí, je voda, kterou rostliny chtěly a nedostaly. Tak vypadá sucho.</p>
      <div class="jb-3">
        <div><svg class="il" viewBox="0 0 260 170" role="img" aria-label="Zima: půda plná, přebytek prosakuje do podzemní vody">
          <rect class="soilbg" x="0" y="40" width="260" height="130"/><path class="soil" d="M0 40H260" stroke-width="2"/>
          <g class="rain" stroke-width="2.5" stroke-linecap="round"><path d="M60 4l-5 14M100 8l-5 14M140 4l-5 14M180 8l-5 14M220 4l-5 14"/></g>
          <rect class="wfill ln" x="60" y="48" width="140" height="70" stroke-width="2"/>
          <g class="rain" stroke-width="2.5" fill="none" stroke-linecap="round"><path d="M100 122v26M90 140l10 10 10-10M160 122v26M150 140l10 10 10-10"/></g>
          <text x="130" y="89" text-anchor="middle">půda je plná</text>
        </svg><b>Zima: déšť je víc než žízeň</b><p id="jb-zima"></p></div>
        <div><svg class="il" viewBox="0 0 260 170" role="img" aria-label="Jaro a léto: rostliny berou vodu ze zásoby v půdě">
          <rect class="soilbg" x="0" y="40" width="260" height="130"/><path class="soil" d="M0 40H260" stroke-width="2"/>
          <circle class="sunf" cx="225" cy="16" r="10"/>
          <g class="plant" stroke-width="2.5" fill="none" stroke-linecap="round"><path d="M130 40V12M130 22q-10 0-14-10M130 20q10 0 14-10"/></g>
          <rect class="house" x="60" y="48" width="140" height="70" stroke-width="2"/><rect class="wfill" x="61" y="88" width="138" height="29"/>
          <path class="plant" d="M130 86V54" stroke-width="2.5"/>
          <text x="130" y="76" text-anchor="middle">zásoba ubývá</text>
        </svg><b>Jaro a léto: žízeň je větší než déšť</b><p id="jb-leto"></p></div>
        <div><svg class="il" viewBox="0 0 260 170" role="img" aria-label="Konec léta: zásoba došla, rostliny vadnou">
          <rect class="soilbg" x="0" y="40" width="260" height="130"/><path class="soil" d="M0 40H260" stroke-width="2"/>
          <circle class="sunf" cx="225" cy="16" r="10"/>
          <g class="dry" stroke-width="2.5" fill="none" stroke-linecap="round"><path d="M130 40V20q0-8-10-6M130 26q8 2 12 10"/></g>
          <rect class="house" x="60" y="48" width="140" height="70" stroke-width="2"/>
          <g class="dry" stroke-width="1.5"><path d="M80 60l10 14M120 56l-6 18M160 62l10 12M100 92l12 10M150 90l-8 16"/></g>
          <text x="130" y="142" text-anchor="middle">zásoba došla</text>
        </svg><b>Konec léta: zásoba došla</b><p>Půda je vyčerpaná, rostliny strádají a výpar klesá. Po suché nebo teplé zimě se půda znovu nenasytí, podzemní voda se nedoplní a deficit se přenáší do dalšího roku.</p></div>
      </div>
    </div>

    <!--FOTO:kyjovka|Kyjovka mezi stromy-->
    <h3 class="jb-ch">3. Prameny slábnou a potoku ubývá</h3>
    <p class="jb-p" id="jb-ch-h"></p>
    <svg class="jb-chart" id="jb-h1" viewBox="0 0 720 200" role="img" aria-label="Vydatnost pramene u Koryčan po letech"></svg>
    <div class="legend"><span><b style="background:var(--water)"></b>pramen Koryčany, průměrná vydatnost za rok (litry za sekundu)</span><span><b class="ln" style="border-color:var(--warn)"></b>klouzavý průměr 10 let</span></div>
    <svg class="jb-chart" id="jb-h2" viewBox="0 0 720 200" role="img" aria-label="Průtok Kyjovky nad nádrží po letech"></svg>
    <div class="legend"><span><b style="background:var(--chip)"></b>Kyjovka nad nádrží, průměrný průtok za rok (litry za sekundu)</span><span><b class="ln" style="border-color:var(--warn)"></b>klouzavý průměr 10 let</span></div>
    <p class="jb-zdroj">Měření ČHMÚ, roční průměry. Odkud jsou data: <a href="https://opendata.chmi.cz/hydrology/groundwater/" target="_blank" rel="noopener">vydatnost pramenů</a> (pramen Koryčany = PB0425), <a href="https://opendata.chmi.cz/hydrology/historical/data/daily/" target="_blank" rel="noopener">průtok Kyjovky</a> (stanice 483100), <a href="https://github.com/Skauti-Korycany/korycany-voda/tree/main/data/hydro" target="_blank" rel="noopener">vybrané řady pro Koryčany</a>. Na webu ČHMÚ: <a href="https://www.chmi.cz/voda/podzemni-vody" target="_blank" rel="noopener">aktuální stav pramenů a vrtů</a>.</p>
    <details class="jb-cist"><summary><b>Pro zvídavé</b> - jak se to měří a jak jistý je pokles</summary><p id="jb-h-n"></p></details>

    <!--FOTO:suche-stromy|Usychající stromy proti modré obloze-->
    <h3 class="jb-ch">4. Horka přibývá</h3>
    <p class="jb-p" id="jb-ch3"></p>
    <svg class="jb-chart" id="jb-l3" viewBox="0 0 720 210" role="img" aria-label="Tropické a supertropické dny, tropické noci a letní maxima 2001-2025"></svg>
    <div class="legend" id="jb-l3-leg"><span><b style="background:var(--bad);border-radius:50%"></b>tropické dny (≥ 30 °C)</span><span><b style="background:var(--hot);transform:rotate(45deg) scale(.8)"></b>supertropické dny (≥ 35 °C)</span><span class="jb-leto"><b class="ln" style="border-color:var(--warn)"></b>letní maxima, průměr VI-VIII (pravá osa)</span><span><b class="ln" style="border-color:var(--bad);border-top-style:dashed;opacity:.6"></b>trend</span></div>
    <p class="jb-zdroj">Měření ČHMÚ v Nemochovicích (8 km od Koryčan).</p>
    <details class="jb-cist"><summary><b>Pro zvídavé</b> - prahy, trendy a jak graf číst</summary><p id="jb-l3-n"></p></details>

    <!--FOTO:tekouci-voda|Rozbouřená hladina s bublinami-->
    <h3 class="jb-ch">5. Když přijde liják</h3>
    <p class="jb-p">Sucho a povodeň nejsou protiklady. Vyschlá a utužená půda nestihne vsáknout, voda steče po povrchu a vezme s sebou ornici. <span id="jb-ch4"></span> Největší deště za den v řadě od roku 1921:</p>
    <div class="jb-lijak" id="jb-lijak"></div>
    <p class="note" id="jb-lijak-n"></p>
    <details class="jb-cist"><summary><b>Pro zvídavé</b> - přibývá lijáků?</summary><p id="jb-lijak-z"></p></details>

    <!--FOTO:odtekajici-voda|Voda přetéká přes kamenný stupeň-->
    <h3 class="jb-ch" id="jb-letos-h">6. Letošek</h3>
    <div class="jb-cards" id="jb-letos"></div>
    <p class="jb-zdroj">Předběžná data ČHMÚ. Výběr období a srovnání s minulými roky najdeš níže v části <a href="#" data-vice="1">Více o tématu</a>.</p>

    <div class="jb-box">
      <div class="jb-eyebrow">Výhled</div>
      <h4>Co nás čeká</h4>
      <p class="jb-p">Do poloviny století se Česko podle klimatických modelů oteplí asi o <b>2 °C</b> proti letům 1981-2010. Srážek za rok bude zhruba stejně, ale víc jich spadne v zimě a méně v létě. Čekat se dají častější a delší sucha a víc škod z přívalových dešťů.</p>
      <details class="jb-cist"><summary><b>Pro zvídavé</b> - rozpětí výhledu a zdroje</summary><p>Podle výpočtů CzechGlobe z klimatických modelů se Česko při nejpravděpodobnějším vývoji do poloviny století oteplí o 2 °C (1,8-2,5 °C) proti letům 1981-2010, v létě o 2,5 °C. Srážek za rok bude zhruba stejně (+3,6 %, s nejistotou -5 až +9 %), v zimě spíš přibudou a padnou jako déšť, v létě ubudou ✅. Víc tepla a méně letního deště znamená vyšší výpar a častější, delší a rychleji nastupující sucha. Mezivládní panel pro změnu klimatu (IPCC) řadí střední Evropu mezi oblasti, kde při oteplení o 2 °C přibude sucha v půdě ✅⏳, a čeká víc škod z přívalových dešťů ✅⏳.</p>
      <p class="src">Zdroje: <a href="https://www.klimatickazmena.cz/odhad-budouciho-vyvoje-teplot2/" target="_blank" rel="noopener">CzechGlobe, klimatickazmena.cz - teploty</a> ✅, <a href="https://www.klimatickazmena.cz/odhad-budouciho-vyvoje-srazek2/" target="_blank" rel="noopener">srážky</a> ✅, <a href="https://www.klimatickazmena.cz/odhad-budouciho-vyvoje-klimatu/" target="_blank" rel="noopener">výhled</a> ✅ (modely CMIP6, Česko celkem); <a href="https://www.ipcc.ch/report/ar6/wg1/figures/chapter-11/figure-11-18/" target="_blank" rel="noopener">IPCC AR6 WGI, obr. 11.18</a> ✅⏳; <a href="https://www.ipcc.ch/report/ar6/wg2/downloads/outreach/IPCC_AR6_WGII_FactSheet_Europe.pdf" target="_blank" rel="noopener">IPCC AR6 WGII, Evropa</a> ✅⏳. Pro konkrétní katastr Koryčan nabízí výpočty <a href="https://www.climrisk.cz/mapa-cr/" target="_blank" rel="noopener">ClimRisk</a>.</p></details>
    </div>

    <div class="jb-cta" id="jb-l-call"></div>

    <details class="jb-vice" id="jb-vice">
      <summary><span><b>Více o tématu</b><br><span class="note">výběr období a srovnání ročníků, trendy v číslech, měsíční bilance, pojmy, metody a zdroje</span></span></summary>
      <h4>Vyber si období</h4>
    <div class="jb-head" style="margin-top:1.2rem">
      <div><h4 style="margin:0">Detail: vybrané období</h4><p class="note" style="margin:.2rem 0 0">Denní data jsou od 1. 1. 2026 (ČHMÚ je zveřejňuje jen pro běžící rok); starší roky jsou v řadách nahoře.</p></div>
      <label class="f" style="margin-left:auto">Období<select id="jb-obd"></select></label>
      <label class="f">od<input type="date" id="jb-od"></label>
      <label class="f">do<input type="date" id="jb-do"></label>
    </div>
    <div class="jb-cards" id="jb-cards"></div>
    <svg class="jb-chart" id="jb-graf" viewBox="0 0 720 230" role="img" aria-label="Denní průběh srážek, teploty a výparu"></svg>
    <div class="legend" id="jb-leg"><span><b style="background:var(--water)"></b>srážky mm/den (světlejší = náhradní stanice)</span><span><b class="ln" style="border-color:var(--bad)"></b>nejvyšší teplota dne °C</span><span><b class="ln" style="border-color:var(--warn)"></b>průměrná teplota dne (průměr za 24 h) °C</span><span><b class="ln" style="border-color:var(--soil);border-top-style:dashed"></b>možný výpar mm/den</span><span><b style="background:var(--bad);border-radius:50%"></b>tropický den (≥ 30 °C)</span><span><b style="background:var(--hot);transform:rotate(45deg) scale(.8)"></b>supertropický den (≥ 35 °C)</span></div>
    <h4 style="margin-top:1rem">Extrémy období</h4>
    <div class="jb-ext" id="jb-ext"></div>
    <h4 style="margin-top:1rem" id="jb-roc-h">Srovnání ročníků</h4>
    <p class="note" id="jb-roc-n"></p>
    <svg class="jb-chart" id="jb-roc" viewBox="0 0 720 200" role="img" aria-label="Srovnání ročníků"></svg>
    <div class="legend"><span><b style="background:var(--chip)"></b>úhrn ve vybraných měsících</span><span><b style="background:var(--bad)"></b>pod 60 % normálu</span><span><b style="background:var(--water)"></b>nad 140 % normálu</span><span><b style="background:var(--accent)"></b>letošek</span><span><b class="ln" style="border-color:var(--fg);border-top-style:dashed"></b>normál 1991-2020</span><span><b style="background:var(--muted);border-radius:50%;width:.4rem;height:.4rem;vertical-align:1px"></b>část dní doplněna z okolní stanice</span></div>
    <div class="jb-rank" id="jb-rank"></div>

      <h4>Trendy v číslech</h4>
    <div class="jb-cards" id="jb-trend-v"></div>
    <div class="jb-cards" id="jb-trend"></div>

      <h4>Srážky minus možný výpar po měsících</h4>
      
      <svg class="jb-chart" id="jb-mes" viewBox="0 0 720 190" role="img" aria-label="Měsíční bilance: zimní měsíce kladné, od března do září záporné"></svg>
      <div class="legend"><span><b style="background:var(--water)"></b>zásoba se doplňuje</span><span><b style="background:var(--dry)"></b>bere se ze zásoby</span><span>srážky Koryčany 1991-2020, možný výpar Nemochovice 2001-2025</span></div>
      <div class="jb-3 jb-facts">
        <div><b>Kam jde déšť v průměru za rok (celé Česko)</b><p>Ze 675 mm srážek asi 505 mm skutečně odejde výparem, 170 mm odteče potoky a z toho asi 72 mm doplní podzemní vodu ✅.</p></div>
        <div><b>Co dělá teplo</b><p>Mezi obdobími 1971-2010 a 1981-2019 se v Česku oteplilo o 0,4 °C. Srážek je skoro stejně (o 1,6 % méně), ale podzemní vody se doplňuje o 7-12 % méně ✅. Víc vody si vezme vzduch.</p></div>
        <div><b>Co z toho plyne pro zahradu</b><p>Každý kubík, který v zimě a při lijáku zasákne místo do kanálu, je zásoba na léto. Proto má smysl udržet vodu tam, kde spadne.</p></div>
      </div>
      <p class="src">Zdroje: <a href="https://www.fao.org/3/x0490e/x0490e0e.htm" target="_blank" rel="noopener">FAO-56, kap. 8</a> ✅⏳ (při nedostatku vody klesá skutečný výpar až k nule); <a href="https://www.vtei.cz/wp-content/uploads/2022/10/6483-casopis-VTEI-5-22-Odhad-prirodnich-zdroju.pdf" target="_blank" rel="noopener">Kašpárek a kol., VTEI 2022/5</a> ✅ (bilance ČR 1981-2019); <a href="https://intranet.chmi.cz/files/portal/docs/tiskove_zpravy/2020/Stav_a_vyvoj_sucha-kveten_2020.pdf" target="_blank" rel="noopener">Národní koalice pro boj se suchem, květen 2020</a> ✅⏳ (zima doplňuje zásoby, letní déšť spotřebuje vegetace, deficit od roku 2015).</p>

    <details class="jb-cist"><summary><b>Pro zvídavé</b> - pojmy, metody a odkud jsou data</summary><p><b>Odkud jsou data.</b> Srážky měří stanice ČHMÚ Koryčany (manuální srážkoměrná stanice, 305 m n. m., úhrn se odečítá jednou denně ráno, řada od listopadu 1920 ✅). Teploty jsou ze stanice ČHMÚ Nemochovice (8 km od Koryčan, měří od prosince 2000 ✅), proto řady teplot a výparu začínají rokem 2001. Než dorazí data ČHMÚ, doplňuje poslední dny <a href="https://sap.pmo.cz/portal/Srazky/cz/pc/Mereni.aspx?id=60&amp;oid=3" target="_blank" rel="noopener">srážkoměr Povodí Moravy pod přehradou</a>. Data ČHMÚ: <a href="https://opendata.chmi.cz/" target="_blank" rel="noopener">opendata.chmi.cz</a>.</p><p><b>Prameny a potok.</b> Vydatnost pramenů měří ČHMÚ (pramen Koryčany, objekt PB0425, 450 m n. m. v Chřibech; do roku 2021 jednou týdně, od roku 2022 denně ✅). Průtok Kyjovky měří stanice ČHMÚ Koryčany nad nádrží (povodí 19,4 km², od listopadu 1967 ✅); je to voda, která do přehrady přitéká z lesů nad ní, tedy bez vlivu řízení přehrady. Roční průměr je jen z úplných let. Data: <a href="https://opendata.chmi.cz/hydrology/" target="_blank" rel="noopener">opendata.chmi.cz/hydrology</a>.</p><p><b>Průměr a normál.</b> Všechna čísla „za rok“ jsou průměry za více let a období je vždy uvedeno. Jednotlivé roky se od průměru liší i o třetinu. <b>Normál</b> je meteorologický pojem: průměr za 30 let, teď se používá období 1991-2020 (<a href="https://wmo.int/media/news/updated-30-year-reference-period-reflects-changing-climate" target="_blank" rel="noopener">WMO</a> ✅). <b>Klouzavý průměr 10 let</b> je průměr vždy z deseti po sobě jdoucích let, vyhlazuje výkyvy. <b>Trend</b> je sklon přímky proložené roky 2001-2025; za 25 let je spolehlivý u teploty, u výparu a tropických dní jde zatím o náznak.</p><p><b>Možný výpar</b> je kolik vody by se vypařilo z trávníku, kdyby jí měl dost (odborně referenční evapotranspirace ET₀, metoda Penman-Monteith podle FAO-56 📄). Počítá se z měřené teploty, vlhkosti vzduchu a větru v Nemochovicích a ze slunečního svitu nejbližší stanice (většinou Staré Město); nepočítá se proti žádné „požadované“ vlhkosti. Když některé měření chybí, nahradí ho odhad z teplot a den je tak označen v datech. Do 15. 11. 2026 jsme počítali jen z teplot (Hargreaves-Samani) a vycházelo to asi o pětinu víc; podrobnosti v kapitole 2 pod „Pro zvídavé“. <b>Srážky minus výpar</b> je žízeň krajiny (odborně klimatická vodní bilance), ne voda, která někam zmizela. <b>Průměrná teplota</b> je průměr dne i noci; horko líp ukazuje nejvyšší teplota dne. Prahy podle ČHMÚ ✅: tropický den = nejvyšší teplota aspoň 30 °C, supertropický aspoň 35 °C (neoficiální název), tropická noc = teplota neklesne pod 20 °C (<a href="https://intranet.chmi.cz/files/portal/docs/tiskove_zpravy/2025/TI_Leto2025.pdf" target="_blank" rel="noopener">ČHMÚ, Klimatologické léto 2025</a>).</p></details>
    <p class="src" id="jb-src"></p>
    </details>
  </div>
</section>

<!-- ======================= MŮJ POZEMEK ======================= -->
<section id="tab-pozemek" class="hidden-tab pz" data-step="1">
  <!--FOTO:mala-tun|Malá tůň v nivě, kolem suchá tráva a vrby-->
  <nav class="pz-prog" aria-label="Postup">
    <ol>
      <li class="cur"><button type="button" data-go="1" aria-current="step"><span class="n">1</span><span class="t">Kde</span></button></li>
      <li><button type="button" data-go="2" disabled><span class="n">2</span><span class="t">Okapy a půda</span></button></li>
      <li><button type="button" data-go="3" disabled><span class="n">3</span><span class="t">Při dešti</span></button></li>
      <li><button type="button" data-go="4" disabled><span class="n">4</span><span class="t">Co udělat</span></button></li>
      <li><button type="button" data-go="5" disabled><span class="n">5</span><span class="t">Výsledek</span></button></li>
    </ol>
  </nav>
  <header class="pz-head" aria-live="polite">
    <div class="jb-kicker" id="pz-h-k">Krok 1 z 5</div>
    <h2 id="pz-h-t">Kolik vody ti uteče při dešti?</h2>
    <p id="pz-h-l">Najdi svůj dům v mapě a klepni na něj.</p>
  </header>
  <div class="pz-grid">
    <div class="pz-mapcol">
      <form class="pz-search" id="pz-search" role="search" autocomplete="off">
        <input type="search" id="pz-adr" placeholder="Ulice a číslo domu, nebo číslo parcely" aria-label="Hledat adresu nebo parcelu" enterkeyhint="search">
        <button type="submit" class="pz-btn">Najít</button>
        <button type="button" class="pz-btn" id="pz-gps" title="Najít mě podle polohy telefonu">◎ Jsem tady</button>
      </form>
      <div class="pz-sug" id="pz-sug" hidden></div>
      <div class="note pz-search-n" id="pz-search-n" aria-live="polite"></div>
      <div class="pz-mapwrap">
        <div id="map" aria-label="Mapa Koryčan - klepni na svůj dům"></div>
        <button type="button" class="pz-mapcover" id="pz-mapcover" data-go="1" aria-label="Změnit místo - zpět na výběr pozemku"><span>Změnit místo</span></button>
      </div>
      <div class="pz-sel" id="w-parc">Zatím nic nevybráno.</div>
      <div class="pz-known">
          <div class="eyebrow">Z map víme <button type="button" class="linkbtn" id="pz-known-x" aria-expanded="false">podrobnosti</button></div>
          <dl class="kv" id="where">
            <dt class="pz-det">Místo</dt><dd class="pz-det" id="w-pos">-</dd>
            <dt>Sklon</dt><dd><span class="num" id="w-slope">-</span> % <span class="note" id="w-slope-n">(po kliku z DMR 5G, průměr v okruhu 15 m)</span></dd>
            <dt>Půda</dt><dd id="w-soil">- <span class="note">(po kliku z mapy půd VÚMOP; upřesníš zkouškou vsaku)</span></dd>
            <dt>Okolí 30 m</dt><dd id="w-okoli">-</dd>
            <dt>Přitéká shora</dt><dd id="w-pritok">- <span class="note">(po výběru parcel z výškopisu)</span></dd>
          </dl>
        </div>
      <p class="note pz-maphint">Katastr a budovy ČÚZK (CC BY 4.0), podklad ZTM a ortofoto ČÚZK. Hledání adresy dělá vyhledávací služba RÚIAN (ČÚZK): hledaný text se pošle jí, u nás se nic neukládá. Poloha telefonu zůstává v telefonu. Vlastníci se nenačítají. <button type="button" class="linkbtn" id="pz-manual">Nechci mapu, zadám plochy ručně</button></p>
    </div>
    <div class="pz-panel">
      <div class="pz-step" data-s="1">
        <div class="pz-box" style="margin-top:0">
          <span class="jb-kicker">Jak to půjde</span>
          <ol class="pz-jak">
            <li><span>1</span><div><b>Klepni v mapě na svůj dům.</b> Má zahrada vlastní parcelu? Klepni i na ni, plochy se sečtou.</div></li>
            <li><span>2</span><div><b>Odpověz na tři otázky:</b> kam vedou okapy, kolik je dlažby a jaká je půda.</div></li>
            <li><span>3</span><div><b>Uvidíš, kolik vody ti při dešti uteče,</b> a vybereš si, co by u tebe šlo udělat.</div></li>
          </ol>
        </div>
        <div id="pz-teaser"></div>
      </div>
      <div class="pz-step" data-s="2">
        <p class="callout" id="pz-manual-n" hidden>Bez mapy počítám s příkladem: střecha 120 m², zahrada 300 m². Oprav to v „Upřesnit čísla“.</p>
        <div class="pz-q" style="margin-top:0"><div class="q"><span class="qn">1</span>Kam vedou svody (okapové roury) ze střechy?</div><div class="pz-chips" data-for="in-drain"></div></div>
        <div class="pz-q"><div class="q"><span class="qn">2</span>Kolik máš dlažby, betonu a štěrku?</div><div class="pz-chips" data-for="in-paved"></div><div class="note" id="pz-paved-n"></div></div>
        <div class="pz-q"><div class="q"><span class="qn">3</span>Jakou máš půdu?</div><div class="pz-chips" data-for="in-soil"></div>
          <div class="note">Předvybráno z mapy půd. Na zahradě může být půda jiná (navezená, ušlapaná), zkouška vsaku to ukáže.</div>
          <details class="pz-mini"><summary>Jak to zjistit sám</summary><p class="note">Vykopej jámu 30 cm, nalij vodu a po 30 minutách změř, o kolik klesla. Přes 8 cm velmi propustná, 4-8 cm propustná, 2-4 cm spíš těžká, pod 2 cm jíl.</p></details></div>
        <details class="pz-more" id="pz-detail"><summary>Upřesnit čísla (plochy v m², sklon, dlažba, zahrada)</summary>
          <div class="inputs">
            <label class="f">Střecha (m²)<input type="number" id="in-roof" value="120" min="0" step="10"></label>
            <label class="f">Zpevněné plochy (m²)<input type="number" id="in-paved" value="0" min="0" step="5"></label>
            <label class="f">Typ zpevnění<select id="in-pavedtype">
          <option value="asfalt_beton_zalita_dlazba">asfalt / beton / zalitá dlažba</option>
          <option value="dlazba_piskove_spary" selected>dlažba s pískovými spárami</option>
          <option value="sterk_upraveny">štěrk</option>
          <option value="zatravnovaci_tvarnice">zatravňovací tvárnice</option></select></label>
            <label class="f">Zelené plochy (m²)<input type="number" id="in-green" value="300" min="0" step="10"></label>
            <label class="f">Co na nich je<select id="in-greentype"><option value="zahrada, trávník > 75 %" selected>hlavně trávník (přes 3/4)</option><option value="zahrada, trávník 50-75 % (záhony, cesty)">trávník s záhony a cestami (1/2 až 3/4)</option></select></label>
            <label class="f">Sklon pozemku (%)<input type="number" id="in-slope" value="4" min="0" max="40" step="1"></label>
            <label class="f">Svody ze střechy<select id="in-drain">
          <option value="100" selected>všechny do kanalizace</option><option value="75">3/4 do kanalizace, 1/4 na pozemek</option><option value="50">půl na půl</option><option value="25">1/4 do kanalizace, 3/4 na pozemek</option><option value="0">všechny na pozemek</option><option value="nevim">nevím</option></select></label>
            <label class="f">Půda (zkouška vsaku, 30 min)<select id="in-soil">
          <option value="A">kleslo přes 8 cm - A, velmi propustná</option>
          <option value="B" selected>kleslo 4-8 cm - B, propustná</option>
          <option value="C">kleslo 2-4 cm - C, málo propustná</option>
          <option value="D">kleslo pod 2 cm - D, jíl, nepropustná</option></select></label>
          </div>
          <p class="note">Střechy jsou půdorysy budov z katastru (ne plocha šikmé střechy). Zeleň = výměra vybraných parcel minus střechy a zpevněné plochy. Půda je předvybraná z mapy hydrologických skupin půd VÚMOP. Převod zkoušky vsaku na skupinu půdy A-D podle brožury Praha 2009 ✅⏳.</p>
        </details>
      </div>
      <div class="pz-step" data-s="3">
        <div class="pz-q" style="margin-top:0"><div class="q">Jaký déšť?</div><div class="pz-chips" data-for="in-rain"></div><div class="note">Vzácné přívalové deště (53, 87 a 94 mm) najdeš níž v části „Pro zvídavé“.</div></div>
        <div id="pz-rain-big"></div>
        <div id="pz-30"></div>
        <div id="pz-pritok"></div>
        <p id="pz-year"></p>
        <details class="pz-more"><summary><b>Pro zvídavé</b>&nbsp;- jak se to počítá, jiný déšť</summary>
          <div class="inputs" style="margin-top:.5rem"><label class="f">Jiný déšť<select id="in-rain">
          <optgroup label="Běžné deště (denní úhrny ČHMÚ Koryčany 1991-2019 ✅)">
            <option value="10" selected>10 mm - běžný déšť, asi 17x za rok</option>
            <option value="20">20 mm - silný déšť, asi 5x za rok</option></optgroup>
          <optgroup label="Návrhový déšť Koryčany, 6 hodin (ČVUT/ČHMÚ 2023 ✅)">
            <option value="32.2" data-n="N2">častý - 32 mm, 1x za 2 roky</option>
            <option value="53.2" data-n="N10">vzácný - 53 mm, 1x za 10 let</option>
            <option value="87" data-n="N100">extrémní - 87 mm, 1x za 100 let</option></optgroup>
          <optgroup label="Další">
            <option value="26.2">26 mm - 60 min, 1x za 5 let (ČSN 75 9010, Brno)</option>
            <option value="93.5">94 mm - den 12. 6. 2012, 2. největší za 105 let (ČHMÚ Koryčany)</option></optgroup></select></label></div>
          <table class="flow" id="flow"></table>
          <p class="note" id="year"></p>
          <p class="note">Střechy a dlažba: součinitele odtoku ČSN 75 9010, první 1 mm deště zůstane na povrchu. Zahrada: metoda SCS-CN (Janeček a kol. 2012) podle půdy; u velkých dešťů vážený průměr běžně vlhké a nasycené půdy (Kavka a kol. 2023). Srážky: návrhové 6hodinové úhrny pro Koryčany (ČVUT a ČHMÚ 2023 ✅). Víc v záložce O modelu.</p>
          <p class="note">Posledních 30 dní: srážky ČHMÚ Koryčany, dny bez ní srážkoměr Povodí Moravy pod přehradou a Nemochovice, předběžná data (stejná jako v Historii); každý déšť se počítá zvlášť. Přítok shora: odhad z výškopisu DMR 5G (mřížka 5 m) a mapy půd, odtok SCS-CN 🤔.</p>
        </details>
      </div>
      <div class="pz-step" data-s="4">
        <div id="pz-zahrada"></div>
        <div class="pz-houba" id="pz-houba"></div>
        <p class="note" style="margin:.8rem 0 .3rem">Čísla platí pro tvůj pozemek a zvolený déšť. Zdroje a podrobnosti najdeš u každého opatření v „Proč a jak“.</p>
        <div class="co" id="pz-co"></div>
        <div id="cards"></div>
        <div class="unfit" id="unfit"></div>
      </div>
      <div class="pz-step" data-s="5">
        <div id="summary"></div>
        <div class="pz-box pz-pp"><h4 id="pz-pp-h">Před a po</h4>
          <div class="bars" id="bars"></div>
          <div class="legend" style="margin-top:.5rem"><span><b style="background:var(--bad)"></b>odteče pryč</span><span><b style="background:var(--water)"></b>zůstane u tebe (vsákne se nebo zadrží)</span></div>
        </div>
        <div class="callout ok" id="scale"></div>
      </div>
    </div>
  </div>
  <div class="pz-nav">
    <div class="pz-mini-h" id="pz-mini-h" aria-hidden="true"></div>
    <button type="button" class="pz-btn" id="pz-back">Zpět</button>
    <button type="button" class="pz-btn pri" id="pz-next" disabled>Dál: okapy a půda</button>
  </div>
</section>

<!-- ======================= CELÉ ÚZEMÍ ======================= -->
<section id="tab-uzemi" class="hidden-tab uz">
  <!--FOTO:velka-tun|Velká tůň pod zalesněným svahem Chřibů-->
  <header class="jb-hero">
    <div class="jb-kicker">Celé území</div>
    <h2 class="jb-title">Kdo v Koryčanech rozhoduje o vodě</h2>
    <p class="jb-lede">Při každém dešti odtéká voda ze střech domů, z velkých areálů i z polí. Tady uvidíš, kolik jí je, kdo o ní rozhoduje a co by se změnilo, kdyby se něco udělalo.</p>
  </header>
  <nav class="uz-obsah" aria-label="Kapitoly">
    <a href="#uz-1"><span class="n">1</span><b>Domácnosti</b><small>když se zapojí víc lidí</small></a>
    <a href="#uz-2"><span class="n">2</span><b>Velké střechy</b><small>firmy, obec, zemědělci</small></a>
    <a href="#uz-3"><span class="n">3</span><b>Pole, louky a les</b><small>jak hospodařit, aby voda neutekla</small></a>
    <a href="#uz-4"><span class="n">4</span><b>Hráz na potoce</b><small>kolik vody zadrží</small></a>
    <a href="#uz-5"><span class="n">5</span><b>Velké projekty</b><small>co musí obec a správci</small></a>
  </nav>
  <div class="uz-dest" role="group" aria-label="Pro jaký déšť počítáme">
    <span class="uz-dest-t">Počítáme pro déšť:</span>
    <div class="uz-dest-c" id="u-dest"></div>
  </div>

  <section class="uz-ch" id="uz-1">
    <div class="jb-kicker">Kapitola 1 · Domácnosti</div>
    <h3 class="jb-ch">Když se zapojí víc lidí</h3>
    <p class="jb-p" id="u-veta"></p>
    <div class="jb-box">
      <span class="jb-kicker">Zkus si to</span>
      <label class="uz-rng"><span>Kolik domácností se zapojí: <b class="num" id="u-pct-val">20</b> %</span><input type="range" id="u-pct" min="0" max="100" value="20"></label>
      <div class="uz-q u-prumer">Co udělají:</div>
      <div class="uz-pack u-prumer" id="u-pack"></div>
      <div class="uz-q">Jedna domácnost:</div>
      <div class="filters" id="u-zaklad" role="group" aria-label="Z čeho počítat jednu domácnost" style="margin-top:.2rem">
        <button type="button" data-z="prumer" aria-pressed="true">průměrná v obci</button>
        <button type="button" data-z="moje" aria-pressed="false" disabled title="Nejdřív spočítej svůj dům">jako můj pozemek</button>
      </div>
      <div class="callout ok" id="u-moje-n" hidden></div>
      <div class="callout" id="u-pozor" hidden></div>
    </div>
    <div class="jb-key" id="u-sum"></div>
    <div class="uz-2">
      <div class="jb-box uz-limit"><span class="jb-kicker">Na co to nestačí</span><p id="u-limit"></p></div>
      <div class="jb-box uz-plus"><span class="jb-kicker">Co to ale je</span><p id="u-plus"></p></div>
    </div>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - upřesnit čísla, rozpad po částech území, zdroje</summary>
      <div class="inputs" style="margin-top:.6rem">
        <label class="f">Rodinných domů v území<input type="number" id="u-n" value="__RD__" min="0" step="10"></label>
        <label class="f u-prumer">Průměrný půdorys domu (m²)<input type="number" id="u-roof" value="__ROOF__" min="0" step="10"></label>
        <label class="f u-prumer">Průměrně zpevněno (m², odhad 🤔)<input type="number" id="u-paved" value="35" min="0" step="5"></label>
        <label class="f">Jiný déšť<select id="u-rain">
          <optgroup label="Běžné deště (denní úhrny ČHMÚ Koryčany 1991-2019 ✅)">
            <option value="10">10 mm - běžný déšť, asi 17x za rok</option>
            <option value="20">20 mm - silný déšť, asi 5x za rok</option></optgroup>
          <optgroup label="Návrhový déšť Koryčany, 6 hodin (ČVUT/ČHMÚ 2023 ✅)">
            <option value="32.2" data-n="N2" selected>liják - 32 mm, 1x za 2 roky</option>
            <option value="53.2" data-n="N10">vzácný liják - 53 mm, 1x za 10 let</option>
            <option value="87" data-n="N100">extrémní liják - 87 mm, 1x za 100 let</option></optgroup>
          <optgroup label="Další">
            <option value="26.2">26 mm - krátká bouřka 60 min, 1x za 5 let (ČSN 75 9010, Brno)</option>
            <option value="93.5">94 mm - den 12. 6. 2012, 2. největší za 105 let (ČHMÚ Koryčany)</option></optgroup></select></label>
      </div>
      <div class="uz-tw"><table class="flow" id="u-table" style="margin-top:.8rem"></table></div>
      <p class="jb-zdroj" id="u-zdroj"></p>
    </details>
  </section>

  <section class="uz-ch" id="uz-2">
    <div class="jb-kicker">Kapitola 2 · Velké střechy</div>
    <h3 class="jb-ch">Kdo rozhoduje o nejvíc vodě</h3>
    <p class="jb-p" id="s-veta"></p>
    <div class="jb-box">
      <h4 id="s-bars-h">Voda ze střech při jednom dešti</h4>
      <div class="uz-bars" id="s-bars"></div>
    </div>
    <h4 class="uz-h4">Kdo s tím může co udělat</h4>
    <div class="uz-kdo" id="s-kdo"></div>
    <div class="callout" id="s-limit"></div>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - celá tabulka podle účelu budov a zdroje</summary>
      <p class="note" id="s-veta-z"></p>
      <div class="uz-tw"><table class="flow" id="s-table" style="margin-top:.6rem"></table></div>
      <p class="jb-zdroj">Budovy ČÚZK INSPIRE BU ✅, účel z RÚIAN. Voda ze střechy = půdorys × déšť, skutečná plocha šikmé střechy je asi o pětinu větší 🤔.</p>
    </details>
  </section>

  <section class="uz-ch" id="uz-3">
    <div class="jb-kicker">Kapitola 3 · Pole, louky a les</div>
    <h3 class="jb-ch">Jak hospodařit, aby voda neutekla</h3>
    <p class="jb-p" id="k-veta">Území má 1 770 ha a skoro všechno jsou pole, louky a les. Jak na nich hospodaří zemědělci a lesníci, rozhoduje, kolik vody při lijáku steče po povrchu do potoka a kolik se vsákne.</p>
    <div class="jb-box">
      <span class="jb-kicker">Jak poznáme, kolik vody z plochy steče</span>
      <p class="uz-cn-t">Každá plocha má <b>číslo odtoku</b>. Čím vyšší, tím víc vody steče po povrchu. Záleží na tom, co na ploše je, v jakém je stavu a jaká je pod ní půda. Opatření na polích ho snižují.</p>
      <svg class="uz-cn" id="k-cn" viewBox="0 0 720 96" role="img" aria-label="Stupnice čísla odtoku pro plochy v území"></svg>
      <div class="uz-bars uz-cn-l" id="k-cn-l"></div>
      <p class="note" id="k-cn-n"></p>
    </div>
    <div class="jb-box">
      <span class="jb-kicker">Zkus si to</span>
      <label class="uz-rng"><span>Pole bez orby, zbytky plodin a meziplodiny na povrchu: <b class="num" id="k-p04-v">0</b> % orné půdy</span><input type="range" id="k-p04" min="0" max="100" value="0"></label>
      <label class="uz-rng"><span>Orba a setí po vrstevnici, s travnatými pásy: <b class="num" id="k-p01-v">0</b> % orné půdy</span><input type="range" id="k-p01" min="0" max="100" value="0"></label>
      <label class="uz-rng"><span>Zatravnit strmá pole (nad 7°): <b class="num" id="k-p06-v">0</b> % z nich</span><input type="range" id="k-p06" min="0" max="100" value="0"></label>
      <label class="uz-chk"><input type="checkbox" id="k-p05"> Zatravnit údolnice, kudy se na polích slévá voda (místa, kam stéká aspoň 1 ha)</label>
      <div class="inputs" style="margin-top:.7rem">
        <label class="f">Stav lesa (hrabanka, podrost)<select id="k-les"><option value="les, dobrý stav (hrabanka, podrost)">dobrý</option><option value="les, střední stav" selected>střední (výchozí)</option><option value="les, špatný stav (pastva, sešlap, bez hrabanky)">špatný</option></select></label>
        <label class="f">Louky a pastviny<select id="k-ttp"><option value="pastvina/louka, pokryv > 75 %" selected>hustý porost (výchozí)</option><option value="pastvina, pokryv 50-75 %">řidší porost</option><option value="pastvina přepasená, pokryv < 50 %">přepasené, holá místa</option></select></label>
      </div>
    </div>
    <div class="callout" id="k-hint" hidden></div>
    <div class="jb-key" id="k-key"></div>
    <h4 class="uz-h4">Kde se z polí smývá půda</h4>
    <p class="uz-cn-t">Mapa ukazuje průměrnou roční ztrátu půdy na orné půdě. Nejvíc se smývá na dlouhých a strmých svazích a tam, kde se voda slévá. Přepni, co by se změnilo.</p>
    <div class="uz-dest-c er-sc" id="er-sc" role="group" aria-label="Způsob hospodaření na mapě eroze">
      <button type="button" aria-pressed="true" data-sc="0">teď (obilniny)</button>
      <button type="button" aria-pressed="false" data-sc="1">bez orby, meziplodiny</button>
      <button type="button" aria-pressed="false" data-sc="2">+ zatravnit strmá pole a údolnice</button>
    </div>
    <div class="uz-map"><div id="er-map" aria-label="Mapa eroze orné půdy"></div></div>
    <div class="er-leg" id="er-leg"></div>
    <p class="note" id="er-sum"></p>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - tabulka ploch, jak se to počítá a zdroje</summary>
      <p class="note">Číslo odtoku je odborně CN z metody SCS-CN; bere se z tabulek podle druhu plochy, jejího stavu a půdy (Janeček a kol. 2012 ✅⏳).</p>
      <p class="note" id="er-sum-z"></p>
      <div class="uz-tw"><table class="flow" id="k-table" style="margin-top:.6rem"></table></div>
      <p class="jb-zdroj" id="k-limit"></p>
      <p class="jb-zdroj" id="k-zdroj">Plochy a půdy ze skutečných dat (ZABAGED využití, hydrologické skupiny půd VÚMOP 2026 - CC BY-NC, DMR 5G) v mřížce 5 m, území modelu 1 772 ha (Kyjovka k jezu před Mouchnicemi). Posuvníky mění stav hospodaření na části plochy; odtok počítá SCS-CN po buňkách. Je to tabulková změna čísla odtoku, ne měření - ukazuje řád, ne přesné číslo.</p>
    </details>
  </section>

  <section class="uz-ch" id="uz-4">
    <div class="jb-kicker">Kapitola 4 · Hráz na potoce</div>
    <h3 class="jb-ch">Kolik vody zadrží hráz</h3>
    <p class="jb-p">Klikni do mapy na modrý potok. Na tom místě se postaví hráz napříč potokem a spočítá se, kam až by voda vystoupala a kolik by se jí vešlo.</p>
    <div class="inputs" style="margin-top:.6rem;max-width:22rem">
      <label class="f">Výška hráze nad dnem potoka<select id="h-vyska">
        <option value="0.5">0,5 m</option><option value="1" selected>1 m</option><option value="1.5">1,5 m</option><option value="2">2 m</option>
        <option value="2.5">2,5 m (vodní dílo)</option><option value="3">3 m (vodní dílo)</option><option value="4">4 m (vodní dílo)</option></select></label>
      <select id="h-rain" hidden aria-hidden="true">
        <option value="10">10</option><option value="20">20</option><option value="26.2">26.2</option>
        <option value="32.2" data-n="N2" selected>32.2</option><option value="53.2" data-n="N10">53.2</option><option value="87" data-n="N100">87</option><option value="93.5">93.5</option></select>
    </div>
    <div class="uz-map"><div id="dam-map" aria-label="Mapa potoků pro hráz"></div></div>
    <div class="callout" id="h-vd" style="border-left-color:var(--accent);display:none"></div>
    <div id="h-out" style="margin-top:.6rem"><p class="note">Toky a terén se načtou po otevření mapy (asi 0,8 MB).</p></div>
    <div class="jb-box uz-bobr"><span class="jb-kicker">Bobr to umí sám</span><p>Bobr evropský na Kyjovce žije a jeho hráze jsou místy vysoké skoro 1 m. Zvedají hladinu, zpomalují odtok a kolem nich vznikají mokřady, kde se usazují splaveniny a daří se dalším druhům. Povolení nepotřebuje. U nás je to silně ohrožený druh.</p></div>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - co model nepočítá a co je potřeba ke stavbě</summary>
      <p class="note" id="h-tech"></p>
      <p class="note">Každá hráz na potoce potřebuje povolení vodoprávního úřadu (ORP Kroměříž) a dohodu se správcem toku. U malých potoků (povodí pod 0,25 km²) a úzkých roklí terén údolí nerozliší, proto se ukáže jen tůň nebo poldr v údolnici s objemem jako rozsah. Model nepočítá ztráty, bezpečnostní přeliv, těleso hráze ani koryto užší než 5 m. Je to odhad pro osvětu, ne návrh hráze. Metoda: docs/JADRO.md, kap. Nádrže; toky ČÚZK ✅, terén DMR 5G. Odtok z povodí k hrázi metodou SCS-CN. Bobr: Ametyst, metodický list Po stopách bobra ✅.</p>
    </details>
  </section>

  <section class="uz-ch" id="uz-5">
    <div class="jb-kicker">Kapitola 5 · Velké projekty</div>
    <h3 class="jb-ch">Co musí udělat obec a správci</h3>
    <p class="jb-p">Tohle jedna rodina ani jeden zemědělec neudělá. Kolik vody tyhle projekty zadrží, tu nepočítáme: bez projektu a měření by to byl jen odhad.</p>
    <div class="uz-ctx" id="u-context"></div>
  </section>

  <div class="jb-cta uz-cta"><div class="jb-cta-t"><h3>Začni u sebe</h3><p>Nejrychleji se dá začít na vlastním pozemku. Spočítej, kolik vody ti uteče a co s tím jde udělat.</p><div class="mot-a"><a href="#" data-tab-go3="pozemek">Spočítej svůj pozemek →</a><a href="#" data-tab-go3="katalog">Katalog opatření →</a></div></div></div>
</section>

<!-- ======================= KATALOG ======================= -->
<section id="tab-katalog" class="hidden-tab kat">
  <!--FOTO:bobri-hraz|Bobří hráz na potoce-->
  <header class="jb-hero">
    <div class="jb-kicker">Katalog opatření</div>
    <h2 class="jb-title">Co se dá udělat</h2>
    <p class="jb-lede">Od sudu pod okapem po rybník. U každého opatření najdeš, co udělá, kolik stojí, kdo ho může udělat a z čeho ho zaplatit.</p>
  </header>
  <div class="jb-box kt-filtr">
    <span class="jb-kicker">Kde</span>
    <div class="kde" id="k-kde"></div>
    <span class="jb-kicker">S čím to pomůže</span>
    <div class="co" id="k-co"></div>
    <p class="kt-count"><span id="k-count"></span> <button type="button" class="linkbtn" id="k-reset" hidden>Zrušit výběr</button></p>
    <details class="pz-more"><summary>Podrobné filtry (pro školu a úřad)</summary>
    <div class="uz-q">Místo</div><div class="filters" id="k-misto"></div>
    <div class="uz-q">Kdo rozhoduje</div><div class="filters" id="k-rozhoduje"></div>
    <div class="uz-q">Účinek</div><div class="filters" id="k-ucinek"></div>
    <div class="uz-q">Peníze a pracnost</div><div class="filters" id="k-fin"><button aria-pressed="false" data-f="otevreno">jen s dotací, která je teď otevřená</button><button aria-pressed="false" data-f="svepomoc">jen svépomoc (za víkend, bez povolení)</button></div>
    </details>
  </div>
  <p class="note kt-n">Čísla jsou pro vzorový dům (100 m² střechy, 50 m² dvora, běžný déšť 10 mm). <a href="#" data-tab-go4="pozemek">Spočítej je pro svůj dům</a>. Zdroje, ceny a podrobnosti jsou u každého opatření v „Proč a jak“.</p>
  <nav class="kt-obsah" id="k-obsah" aria-label="Skupiny opatření"></nav>
  <div id="k-cards"></div>
</section>

<!-- ======================= O MODELU ======================= -->
<section id="tab-model" class="hidden-tab om uz">
  <!--FOTO:odtekajici-voda-2|Voda přepadá přes stupeň v korytě-->
  <header class="jb-hero">
    <div class="jb-kicker">O modelu</div>
    <h2 class="jb-title">Jak to počítáme a co ještě neumíme</h2>
    <p class="jb-lede">Aplikace je zjednodušený model pro osvětu: pomáhá rozhodnout, kde začít. Není to projekt stavby. Tady je, odkud čísla jsou, co je hotové a co ještě chybí.</p>
  </header>
  <nav class="uz-obsah" aria-label="Kapitoly">
    <a href="#om-1"><span class="n">1</span><b>Co je hotové</b><small>a co ještě chybí</small></a>
    <a href="#om-2"><span class="n">2</span><b>Jak se počítá</b><small>metody a vzorce</small></a>
    <a href="#om-3"><span class="n">3</span><b>Odkud jsou data</b><small>zdroje a licence</small></a>
    <a href="#om-4"><span class="n">4</span><b>Z čeho to zaplatit</b><small>dotace a další cesty</small></a>
    <a href="#om-5"><span class="n">5</span><b>Co model neumí</b><small>a kdo za ním stojí</small></a>
  </nav>

  <section class="uz-ch" id="om-1">
    <div class="jb-kicker">Kapitola 1 · Stav</div>
    <h3 class="jb-ch">Co je hotové a co chybí</h3>
    <p class="jb-p">Aplikace běží na skutečných datech o terénu, půdě, budovách a srážkách v Koryčanech, ale zatím jsme ji neporovnali s měřením průtoku v potoce. Model je tedy zatím <b>nevalidovaný</b>.</p>
    <div class="om-stav">
      <div class="om-s ok"><span class="jb-kicker">Hotovo</span><ul>
        <li><b>Historie:</b> srážky ČHMÚ Koryčany od roku 1921, teploty od roku 2001, měřené prameny a průtok Kyjovky, možný výpar z měření (Penman-Monteith); denní data se stahují sama čtyřikrát denně.</li>
        <li><b>Můj dům a pozemek:</b> skutečné parcely a budovy z katastru, sklon z výškopisu, půda z mapy VÚMOP, skutečný déšť za posledních 30 dní.</li>
        <li><b>Půda:</b> podrobná mapa hydrologických skupin půd od VÚMOP (27. 10. 2026), i pro les a zástavbu; dřív byl skoro 40 % území odhad.</li>
        <li><b>Celé území:</b> střechy podle účelu budov, odtok z polí, luk a lesů po čtvercích 5 m, eroze orné půdy, objem vody za hrází na potoce.</li>
        <li><b>Katalog:</b> 66 opatření s účinkem, cenou, zdrojem a cestou k penězům.</li></ul></div>
      <div class="om-s wip"><span class="jb-kicker">Rozpracováno</span><ul>
        <li><b>Měření:</b> reakce Stříbrníku na déšť u Kachníku (léto 2026) je zpracovaná; data z přehrady od Povodí Moravy zatím nemáme.</li>
        <li><b>Zkouška s lidmi:</b> Můj dům a pozemek prošel prvním testem s občanem a podle něj se upravil.</li></ul></div>
      <div class="om-s no"><span class="jb-kicker">Chybí</span><ul>
        <li><b>Ověření na měření</b> (validace): porovnat výpočet s průtokem v potoce po skutečném dešti.</li>
        <li><b>Průběh povodňové vlny:</b> model počítá objemy vody, ne to, jak rychle vlna přijde a jak ji opatření zpomalí.</li>
        <li><b>Klima 2050 a 2090 v číslech pro Koryčany:</b> zatím jen výhled CzechGlobe a IPCC v Historii.</li>
        <li><b>Horko a vítr jako mapa</b> a <b>formulář pro měření školy</b>.</li></ul></div>
    </div>
  </section>

  <section class="uz-ch" id="om-2">
    <div class="jb-kicker">Kapitola 2 · Metody</div>
    <h3 class="jb-ch">Jak se počítá</h3>
    <p class="jb-p">Otázka je vždy stejná: kolik vody z deště zůstane a kolik odteče. Počítáme jednoduchými ověřenými metodami, aby se dal každý výsledek přepočítat ručně.</p>
    <p class="note om-zn">Značky u čísel: ✅ zdroj jsme otevřeli a ověřili, ⏳ zdroj starší než rok, 📄 citováno z druhé ruky, 🤔 odhad, 💻 neověřeno.</p>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - metody po záložkách</summary>
    <div class="uz-kdo om-met" style="margin-top:.6rem">
      <div><b>Historie</b><span class="v">srážky, výpar, horko</span><ul><li>Denní srážky a teploty ČHMÚ (Koryčany, Nemochovice), předběžná data Povodí Moravy.</li><li>Možný výpar podle Penman-Monteith (FAO-56): teplota, vlhkost, vítr a sluneční svit ze stanic ČHMÚ.</li><li>Tropický den od 30 °C, tropická noc od 20 °C (ČHMÚ).</li></ul></div>
      <div><b>Můj dům a pozemek</b><span class="v">jeden pozemek, jeden déšť</span><ul><li>Střechy a dlažba: součinitel odtoku podle ČSN 75 9010, první 1 mm deště zůstane na povrchu.</li><li>Zahrada: metoda SCS-CN podle půdy A-D (Janeček a kol. 2012).</li><li>Účinek opatření jen tam, kde je doložený vzorcem nebo měřením.</li></ul></div>
      <div><b>Celé území</b><span class="v">1 770 ha nad jezem u Mouchnic</span><ul><li>Odtok z krajiny SCS-CN po čtvercích 5 m (výškopis DMR 5G, ZABAGED, půdy VÚMOP); u lijáků váha nasycené půdy podle Kavky a kol. 2023.</li><li>Eroze orné půdy USLE (R faktor VÚMOP/ČHMÚ 2022).</li><li>Nádrž za hrází: kam vystoupá voda v terénu DMR 5G.</li></ul></div>
      <div><b>Katalog</b><span class="v">66 opatření</span><ul><li>Každý účinek má zdroj a značku původu.</li><li>Nejistota jako rozsah, ne jedno číslo.</li><li>Odhady (🤔) se do součtů nepočítají.</li></ul></div>
    </div>
    </details>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - konstanty a vzorce</summary>
      <div id="konst" class="src"></div>
    </details>
  </section>

  <section class="uz-ch" id="om-3">
    <div class="jb-kicker">Kapitola 3 · Data</div>
    <h3 class="jb-ch">Odkud jsou data</h3>
    <p class="jb-p">Jen z veřejných zdrojů státních a odborných institucí: mapy a katastr ČÚZK, měření ČHMÚ, půdy VÚMOP. Osobní údaje (vlastníci pozemků, adresy) aplikace nenačítá ani neukládá.</p>
    <details class="jb-cist uz-det"><summary><b>Pro zvídavé</b> - tabulka zdrojů a licencí</summary>
    <p class="note">Mapy a data ČÚZK jsou pod licencí CC BY 4.0.</p>
    <div class="uz-tw"><table class="flow om-data">
      <tr><th>co</th><th>odkud</th><th>k čemu</th></tr>
      <tr><td>výškopis DMR 5G, parcely, budovy, ZABAGED, mapy a ortofoto</td><td>ČÚZK, CC BY 4.0 ✅</td><td>sklon, kam teče voda, střechy, využití ploch</td></tr>
      <tr><td>hydrologické skupiny půd (HSP 2026)</td><td>VÚMOP, v.v.i., CC BY-NC (jen nekomerčně) ✅</td><td>jak rychle se vsákne voda (skupina půdy A-D)</td></tr>
      <tr><td>bonitované půdně ekologické jednotky (BPEJ)</td><td>Státní pozemkový úřad ✅</td><td>jak snadno se půda smývá (eroze)</td></tr>
      <tr><td>vydatnost pramenů a průtok Kyjovky</td><td>ČHMÚ, otevřená data hydrologie ✅</td><td>Historie: jestli vody v krajině ubývá</td></tr>
      <tr><td>účel budov, hledání adres</td><td>RÚIAN (ČÚZK) ✅</td><td>velké střechy, hledání adresy</td></tr>
      <tr><td>denní srážky a teploty</td><td>ČHMÚ, otevřená data (podmínky užití ještě zapisujeme); Povodí Moravy, srážkoměr u přehrady (předběžná data)</td><td>Historie, skutečný déšť za 30 dní</td></tr>
      <tr><td>návrhové deště N2-N100</td><td>ČVUT a ČHMÚ, metodika 2023 ✅</td><td>lijáky jednou za 2, 10 a 100 let</td></tr>
      <tr><td>R faktor eroze 2022</td><td>VÚMOP a ČHMÚ ✅</td><td>smyv půdy z polí</td></tr>
      <tr><td>toky, kritické body přívalových povodní</td><td>ČÚZK ✅, VÚV TGM (CC BY 4.0) ✅</td><td>hráz na potoce, místa ohrožená přívalem</td></tr>
      <tr><td>tabulky čísla odtoku (CN)</td><td>Janeček a kol. 2012 ✅⏳, USDA TR-55</td><td>odtok ze zahrad, polí a lesů</td></tr>
    </table></div>
    </details>
  </section>

  <section class="uz-ch" id="om-4">
    <div class="jb-kicker">Kapitola 4 · Peníze</div>
    <h3 class="jb-ch">Z čeho to zaplatit</h3>
    <p class="jb-p">Nejrychlejší cesta jsou vlastní peníze: bez žádostí a bez čekání, a řada opatření na zahradě stojí málo nebo skoro nic. Pro větší věci jsou tu dotace. U každé je odkaz a jedna věta: kdy, kolik a na co. Dotace se mění, před žádostí vždy otevři odkaz.</p>
    <div id="progs" class="om-progs"></div>
  </section>

  <section class="uz-ch" id="om-5">
    <div class="jb-kicker">Kapitola 5 · Hranice</div>
    <h3 class="jb-ch">Co model neumí</h3>
    <ul class="om-neumi">
      <li><b>Nenahradí projekt.</b> Pro stavbu nádrže, poldru nebo vsaku je potřeba projektant, hydrogeolog a povolení.</li>
      <li><b>Neukáže zatopené ulice.</b> Rozliv vody po obci (2D hydraulika) je úloha pro specializované programy.</li>
      <li><b>Nezná skutečný stav každého pozemku.</b> Kam vedou okapy, kolik je dlažby nebo jak se hospodaří na poli, víš líp ty.</li>
      <li><b>Nepočítá podzemní vodu</b> a to, jak rychle se po dešti doplní studny.</li>
    </ul>
    <div class="jb-box"><span class="jb-kicker">Kdo za tím stojí</span><p>Aplikaci připravuje skautský oddíl v Koryčanech spolu se ZŠ Koryčany (program Ekoškola). Je nekomerční a otevřená: kód i data jsou veřejně na <a href="https://github.com/Skauti-Korycany/korycany-voda" target="_blank" rel="noopener">GitHubu</a>, podrobný stav práce je na <a href="stav.html">stránce Stav projektu</a>.</p></div>
  </section>
</section>

<footer>Skautský oddíl Hříběcí hory, Koryčany, s ZŠ Koryčany. Data: ČÚZK (CC BY 4.0), katalog opatření v__KATV__ z __KATD__ (vlastní kompilace, zdroje u každé položky). Data počasí k __POCD__.</footer>
</main>

<script>__LEAFLET_JS__</script>
<script>
const D = __DATA__;
const K = D.konstanty;
const C = K.soucinitel_odtoku;
const RAIN_Y = K.srazky_rocni_mm.hodnota/1000; // m
const ZN = {overeno:"✅",overeno_stare:"✅⏳",citace:"📄",odhad:"🤔",pamet:"💻"};
const CZ = D.ciselniky;
const byId = Object.fromEntries(D.opatreni.map(o=>[o.id,o]));
const fmt = (x,d=1)=> (Math.round(x*10**d)/10**d).toLocaleString("cs-CZ",{minimumFractionDigits:d,maximumFractionDigits:d});
const fmt0 = x=> Math.round(x).toLocaleString("cs-CZ");
function cIdx(slope){return slope<1?0:slope<=5?1:2;}
function coef(key,slope){const a=C[key]; return Array.isArray(a)?a[cIdx(slope)]:a;}

// ---------- tabs
document.querySelectorAll('nav.tabs button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('nav.tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));
  ['jakbylo','pozemek','uzemi','katalog','model'].forEach(t=>{document.getElementById('tab-'+t).classList.toggle('hidden-tab',t!==b.dataset.tab);});
  if(b.dataset.tab==='pozemek'||b.dataset.tab==='uzemi') nactiMapovaData();
  if(b.dataset.tab==='pozemek') setTimeout(()=>map.invalidateSize(),50);
  if(b.dataset.tab==='uzemi') setTimeout(()=>{ hrazInit(); erozeInit(); },50);
  try{localStorage.setItem('kor_tab',b.dataset.tab)}catch(e){}
}));

// ---------- mapa
const map = L.map('map',{zoomControl:true}).setView([49.1066,17.1650],16);
const ztm = L.tileLayer('https://ags.cuzk.gov.cz/arcgis1/rest/services/ZTM_WM/MapServer/WMTS/tile/1.0.0/ZTM_WM/default/GoogleMapsCompatible/{z}/{y}/{x}',{maxZoom:19,attribution:'ČÚZK - on-line (ZTM)'}).addTo(map);
const orto = L.tileLayer.wms('https://ags.cuzk.gov.cz/arcgis1/services/ORTOFOTO/MapServer/WMSServer',{layers:'0',format:'image/jpeg',maxZoom:19,attribution:'ČÚZK - on-line (Ortofoto)'});
L.control.layers({'ZTM (ČÚZK)':ztm,'Ortofoto (ČÚZK)':orto},null,{collapsed:true}).addTo(map);
let tilesOk=false; ztm.on('load',()=>{tilesOk=true});
setTimeout(()=>{ if(!tilesOk){ const d=document.createElement('div'); d.className='note'; d.style.cssText='position:absolute;inset:auto 8px 8px 8px;background:var(--panel);padding:.4rem .6rem;border-radius:4px;z-index:800'; d.textContent='Podklad ČÚZK se nenačetl (prohlížeč bez sítě, nebo náhled v omezeném prostředí). Mapa je jen kulisa, výpočty fungují.'; document.getElementById('map').appendChild(d);} },6000);
let marker=null;
map.on('click',e=>{
  if(typeof PZ!=='undefined' && PZ.step!==1) return;
  if(marker) marker.remove();
  marker = L.marker(e.latlng,{icon:L.divIcon({className:'',html:'<div class="pin"></div>',iconSize:[14,14],iconAnchor:[7,7]})}).addTo(map);
  document.getElementById('w-pos').innerHTML = '<span class="num">'+e.latlng.lat.toFixed(5)+' N, '+e.latlng.lng.toFixed(5)+' E</span> <span class="note">(nikam se neukládá)</span>';
  vyberParcelu(e.latlng.lng, e.latlng.lat);
  odvodZMapy(e.latlng.lng, e.latlng.lat);
});
// ---------- parcely a budovy (CUZK INSPIRE CP + BU, CC BY 4.0) - vyber klikanim, scita se
const BASE = location.pathname.includes('/prototyp/') ? '../' : '';
const PARC = {feats:[], layer:null, vybrane:new Set(), zvyr:null, budovy:null};
const vBodu = (ring, x, y) => { let inside=false; for(let i=0,j=ring.length-1;i<ring.length;j=i++){ const [xi,yi]=ring[i],[xj,yj]=ring[j]; if((yi>y)!==(yj>y) && x < (xj-xi)*(y-yi)/(yj-yi)+xi) inside=!inside; } return inside; };
const canvasR = L.canvas({padding:0.5});
// mapova data (~13 MB) se stahuji az pri otevreni Muj pozemek nebo Cele uzemi, ne pri prvnim nacteni stranky (mobilni data)
function nactiMapovaData(){ if(nactiMapovaData.uz) return; nactiMapovaData.uz=true; nactiParcely(); nactiJadro(); }
function nactiParcely(){
fetch(BASE+'data/parcely.geojson').then(r=>r.json()).then(gj=>{
  PARC.feats = gj.features.map((f,k)=>{ const ring=f.geometry.coordinates[0]; let a=[Infinity,Infinity,-Infinity,-Infinity]; for(const [x,y] of ring){ if(x<a[0])a[0]=x; if(y<a[1])a[1]=y; if(x>a[2])a[2]=x; if(y>a[3])a[3]=y; } return {k, f, ring, diry:f.geometry.coordinates.slice(1), bbox:a}; });
  PARC.layer = L.geoJSON(gj,{renderer:canvasR, interactive:false, style:{color:'#7a5a3a',weight:0.7,fill:false,opacity:0.8}});
  PARC.zvyr = L.featureGroup().addTo(map);
  const ukaz=()=>{ if(map.getZoom()>=16){ if(!map.hasLayer(PARC.layer)) PARC.layer.addTo(map); } else if(map.hasLayer(PARC.layer)) map.removeLayer(PARC.layer); };
  map.on('zoomend',ukaz); ukaz();
}).catch(err=>{ console.warn('parcely', err); document.getElementById('w-parc').innerHTML='parcely se nenačetly - plochy zadej ručně'; });
fetch(BASE+'data/budovy.geojson').then(r=>r.json()).then(gj=>{
  PARC.budovy = L.geoJSON(gj,{renderer:canvasR, interactive:false, style:{color:'#5c4a3a',weight:0.5,fillColor:'#8a7a6a',fillOpacity:0.5}});
  const ukaz=()=>{ if(map.getZoom()>=16){ if(!map.hasLayer(PARC.budovy)) PARC.budovy.addTo(map); } else if(map.hasLayer(PARC.budovy)) map.removeLayer(PARC.budovy); };
  map.on('zoomend',ukaz); ukaz();
}).catch(()=>{});
}
function najdiParcelu(lon,lat){
  for(const p of PARC.feats){ if(lon<p.bbox[0]||lon>p.bbox[2]||lat<p.bbox[1]||lat>p.bbox[3]) continue; if(vBodu(p.ring,lon,lat) && !p.diry.some(d=>vBodu(d,lon,lat))) return p; }
  return null;
}
function vyberParcelu(lon,lat){
  if(!PARC.feats.length) return;
  const p = najdiParcelu(lon,lat);
  if(!p){ $('w-parc').innerHTML = 'tady katastr parcelu nemá (mimo stažená k.ú.) - plochy zadej ručně'; return; }
  if(PARC.vybrane.has(p.k)) PARC.vybrane.delete(p.k); else PARC.vybrane.add(p.k);
  prekresliVyber();
}
function prekresliVyber(){
  PARC.zvyr.clearLayers();
  let A=0, roof=0, bud=0, rd=0; const popis=[];
  for(const k of PARC.vybrane){ const p=PARC.feats[k], q=p.f.properties; A+=q.plocha_m2; roof+=q.strechy_m2; bud+=q.budov; rd+=q.rd;
    L.geoJSON(p.f,{style:{color:'#1f6f8b',weight:2.5,fillColor:'#1f6f8b',fillOpacity:0.12}}).addTo(PARC.zvyr);
    popis.push(`${q.cislo} (${fmt0(q.plocha_m2)} m²${q.budov?', '+(q.budov===1?'1 budova':q.budov+(q.budov<5?' budovy':' budov')):''})`); }
  if(typeof pzUI==='function') pzUI();
  if(!PARC.vybrane.size){ PRITOK=null; $('w-parc').innerHTML='Zatím nic nevybráno.'; return; }
  const paved = +$('in-paved').value||0;
  $('in-roof').value = Math.round(roof);
  $('in-green').value = Math.max(0, Math.round(A - roof - paved));
  $('w-parc').innerHTML = `<b>Vybráno ${fmt0(A)} m², z toho střechy ${fmt0(roof)} m²</b> <button type="button" id="w-parc-x" class="linkbtn">zrušit výběr</button><div class="note">${PARC.vybrane.size===1?'parcela':'parcely'} č. ${popis.join(', ')}</div>`;
  $('w-parc-x').onclick=()=>{ PARC.vybrane.clear(); PRITOK=null; prekresliVyber(); recalc(); };
  recalc();
}
document.getElementById('in-paved').addEventListener('input',()=>{ if(PARC.vybrane.size){ let A=0,roof=0; for(const k of PARC.vybrane){ const q=PARC.feats[k].f.properties; A+=q.plocha_m2; roof+=q.strechy_m2; } document.getElementById('in-green').value=Math.max(0,Math.round(A-roof-(+document.getElementById('in-paved').value||0))); } });
// ---------- jadro: sklon, puda, okoli z rastru (web/jadro.js + data/web)
let jadroStav = 'nacitam';
const HSPN = {1:'A, velmi propustná',2:'B, propustná',3:'C, málo propustná',4:'D, jíl, nepropustná'};
const LEG = {};
function nactiJadro(){
fetch(BASE+'data/vyuziti_pudy.json').then(r=>r.json()).then(j=>Object.assign(LEG,j.legenda)).catch(()=>{});
Jadro.nacti(BASE+'data/web/', {bez:['smer_v'], toky:false}).then(()=>{ jadroStav='ok'; return fetch(BASE+'data/povodi.geojson').then(r=>r.json()); }).then(gj=>{ krajinaHistogram(gj); renderKrajina(); }).catch(err=>{ jadroStav = jadroStav==='ok' ? jadroStav : 'chyba'; console.warn('jadro/krajina', err); $('k-zdroj').textContent='Rastry nebo povodí se nenačetly - tato část nefunguje.'; });
}
// ---------- krajina: histogram bunek uzemi modelu: trida x HSP x udolnice x svah
const KRAJ = {h:{}, e:{}, n:0};   // e = suma K*LS (USLE) orne pudy na klic
function krajinaHistogram(gj){
  const f = gj.features.find(x=>x.properties.typ==='uzemi_modelu'); if(!f) return;
  const geom = f.geometry.type==='Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
  let bunky=[]; for(const poly of geom) bunky = bunky.concat(Jadro.bunkyPolygonu(poly[0], poly.slice(1)));
  KRAJ.orna = bunky.filter(i=>Jadro.vyuziti(i)===1 && Jadro.p.usle_ls && Jadro.p.usle_ls[i] && Jadro.p.usle_k[i]);
  KRAJ.ornaM = new Uint8Array(Jadro.ncol*Jadro.nrow); for(const i of KRAJ.orna) KRAJ.ornaM[i]=1; KRAJ.ornaBB = Jadro.obalMasky(KRAJ.ornaM, 300); KRAJ.geom = geom;
  { let a=[Infinity,Infinity,-Infinity,-Infinity]; for(const poly of geom) for(const [x,y] of poly[0]){ a[0]=Math.min(a[0],x); a[1]=Math.min(a[1],y); a[2]=Math.max(a[2],x); a[3]=Math.max(a[3],y); } KRAJ.bbox=a; }
  const UD = 400; // bunek 5 m = 1 ha
  for(const i of bunky){ const v=Jadro.vyuziti(i), h=Jadro.hsp(i); if(!v||!h) continue; const a=Jadro.p.akumulace[i], ud=(a && Math.pow(10,(a-1)/40)>=UD)?1:0; const sk=Jadro.sklonDeg(i), sv=(sk!=null&&sk>=7)?1:0; const k=v+'|'+h+'|'+ud+'|'+sv; KRAJ.h[k]=(KRAJ.h[k]||0)+1; KRAJ.n++; if(v===1 && Jadro.p.usle_ls && Jadro.p.usle_ls[i]){ KRAJ.e[k]=(KRAJ.e[k]||0)+Jadro.p.usle_ls[i]/10*Jadro.p.usle_k[i]/100; } }
}
const ORNA='1', TTP='3', LES=['4','41','42','43'];
function cnZ(trida, varianta, h){ const t=D.cn_tabulka[trida]; if(!t) return null; const v=t.varianty[varianta]||t.varianty[t.vychozi]; return v ? v['ABCD'[h-1]] : null; }
function qmm(P, cn){ if(!cn) return 0; const S=25400/cn-254, Ia=0.2*S; return P<=Ia?0:(P-Ia)*(P-Ia)/(P-Ia+S); }
// vazeni pres tvary deste a stav nasyceni (Kavka a kol. 2023 tab. 6) - jen pro navrhove deste N2/N10/N100; jinak CN2
function vahaCN3Sel(sel){ const n=sel.selectedOptions[0]?.dataset.n; return n && D.navrhove.podil_tvaru_pct[n] ? Jadro.vahaCN3(D.navrhove.podil_tvaru_pct[n], D.navrhove.qAPI) : 0; }
function qv(P, cn, w3){ return qmm(P,cn)*(1-w3) + qmm(P, Jadro.cnProIPS(cn,3))*w3; }
function renderKrajina(){
  if(!KRAJ.n) return;
  const P = +$('u-rain').value, A=25, W3=vahaCN3Sel($('u-rain')), NKEY=$('u-rain').selectedOptions[0]?.dataset.n;
  const p04=+$('k-p04').value/100, p01=+$('k-p01').value/100, p06=+$('k-p06').value/100, p05=$('k-p05').checked, les=$('k-les').value, ttp=$('k-ttp').value;
  ['p04','p01','p06'].forEach(k=>$('k-'+k+'-v').textContent=$('k-'+k).value);
  const sk = {}; // trida -> {ha, q0, q1}
  const RU=K.usle.R_korycany.orna_prumer, C0=0.2, HA=A/1e4;
  const add=(name, n, cn0, cn1, kls, c1, pf)=>{ const o=sk[name]||(sk[name]={ha:0,q0:0,q1:0,cn0:0,cn1:0,q0s:0,q0n:0,e0:0,e1:0}); if(kls){ o.e0+=RU*kls*C0*HA; o.e1+=RU*kls*(c1==null?C0:c1)*(pf||1)*HA; } o.ha+=n*A/1e4; o.q0+=qv(P,cn0,W3)/1000*n*A; o.q1+=qv(P,cn1,W3)/1000*n*A; o.q0s+=qmm(P,cn0)/1000*n*A; o.q0n+=qmm(P,Jadro.cnProIPS(cn0,3))/1000*n*A; o.cn0+=cn0*n; o.cn1+=cn1*n; };
  for(const [k,n] of Object.entries(KRAJ.h)){
    const [v,hs,ud,sv]=k.split('|'); const h=+hs; const t=D.cn_tabulka[v]; if(!t) continue;
    const cn0=cnZ(v, t.vychozi, h); let cn1=cn0, name=t.nazev;
    if(v===ORNA){ name='orná půda'; const e=KRAJ.e[k]||0, eu=e/n; const Pv = sv==='1'?0.9:0.65;  // P vrstevnicove: Janecek 0,6-0,7 do 6 st., 0,8-1,0 nad
      const cnTTP=cnZ(TTP,'pastvina/louka, pokryv > 75 %',h), cnP04=cnZ(ORNA,'obilniny, zbytky na povrchu, dobrý stav',h), cnP01=cnZ(ORNA,'obilniny, vrstevnicově + pásy + zbytky, dobrý stav',h);
      if(p05 && ud==='1'){ add(name,n,cn0,cnTTP,e,0.01); continue; }
      // podily se skladaji: zatravneni svazite (jen sv=1) -> z ostatku vrstevnicove -> z ostatku pudoochranne -> zbytek vychozi
      let zb=n; if(sv==='1'&&p06>0){ const m=n*p06; add(name,m,cn0,cnTTP,eu*m,0.01); zb-=m; }
      const m1=zb*p01; if(m1>0) add(name,m1,cn0,cnP01,eu*m1,0.1,Pv); zb-=m1;
      const m2=zb*Math.max(0,p04-p01); if(m2>0) add(name,m2,cn0,cnP04,eu*m2,0.1); zb-=m2;
      if(zb>0) add(name,zb,cn0,cn0,eu*zb); continue; }
    if(LES.includes(v)){ name='les'; cn1=cnZ(v,les,h); }
    else if(v===TTP){ name='louky a pastviny'; cn1=cnZ(v,ttp,h); }
    add(name,n,cn0,cn1);
  }
  // male tridy (< 5 ha) sloucit do "ostatni"
  const ost={ha:0,q0:0,q1:0,cn0:0,cn1:0,q0s:0,q0n:0,e0:0,e1:0}; for(const [nm,o] of Object.entries(sk)) if(o.ha<5){ ost.ha+=o.ha; ost.q0+=o.q0; ost.q1+=o.q1; ost.q0s+=o.q0s; ost.q0n+=o.q0n; ost.e0+=o.e0; ost.e1+=o.e1; ost.cn0+=o.cn0; ost.cn1+=o.cn1; delete sk[nm]; }
  if(ost.ha>0) sk['ostatní (třídy pod 5 ha)']=ost;
  const rows=Object.entries(sk).sort((a,b)=>b[1].ha-a[1].ha); let H=0,Q0=0,Q1=0,Q0s=0,Q0n=0,E0=0,E1=0,HO=0; rows.forEach(([nm,o])=>{H+=o.ha;Q0+=o.q0;Q1+=o.q1;Q0s+=o.q0s;Q0n+=o.q0n;E0+=o.e0;E1+=o.e1; if(nm==='orná půda') HO=o.ha;});
  $('k-table').innerHTML=`<tr><th>plocha</th><th class="num">ha</th><th class="num">číslo odtoku teď</th><th class="num">po změně</th><th class="num">odteče teď m³</th><th class="num">po změně m³</th><th class="num">rozdíl</th><th class="num">eroze teď t/rok</th><th class="num">po změně</th></tr>`+
    rows.map(([nm,o])=>`<tr><td>${nm}</td><td class="num">${fmt0(o.ha)}</td><td class="num">${fmt0(o.cn0/(o.ha*1e4/A))}</td><td class="num">${fmt0(o.cn1/(o.ha*1e4/A))}</td><td class="num">${fmt0(o.q0)}</td><td class="num">${fmt0(o.q1)}</td><td class="num">${o.q0-o.q1>0.5?'-'+fmt0(o.q0-o.q1):(o.q1-o.q0>0.5?'+'+fmt0(o.q1-o.q0):'')}</td><td class="num">${o.e0?fmt0(o.e0):'-'}</td><td class="num">${o.e0?fmt0(o.e1):'-'}</td></tr>`).join('')+
    `<tr class="total"><td>celkem při ${fmt0(P)} mm</td><td class="num">${fmt0(H)}</td><td></td><td></td><td class="num">${fmt0(Q0)}</td><td class="num">${fmt0(Q1)}</td><td class="num">${fmt0(Q1-Q0)}</td><td class="num">${fmt0(E0)}</td><td class="num">${fmt0(E1)}</td></tr>`;
  const dQ=Q0-Q1;
  const IA_UZ = 0.2*(25400/D.uzemi.cn_vazene-254), Ia=cn=>0.2*(25400/cn-254);
  // stupnice cisla odtoku (CN): prumer tridy v uzemi
  const cnTr=nm=>{ const o=sk[nm]; return o&&o.ha>0 ? o.cn0/(o.ha*1e4/A) : null; };
  const BODY=[['les','les'],['louky a pastviny','louky'],['zahrada','zahrady'],['orná půda','orná půda'],['budova','střechy, silnice']].map(([k,l])=>[l,cnTr(k)]).filter(x=>x[1]).sort((a,b)=>a[1]-b[1]);
  { const x=cn=>40+(cn-50)/50*640, Y=40; let s=`<line class="ax" x1="40" x2="680" y1="${Y}" y2="${Y}" stroke-width="6" stroke-linecap="round"/>`;
    s+=`<text class="t" x="40" y="${Y+44}">50 = vsákne se víc</text><text class="t" x="680" y="${Y+44}" text-anchor="end">steče víc = 100</text>`;
    // blizka cisla (do 6) do jedne skupiny s jednim popiskem; skupiny stridave nad a pod stupnici
    const grp=[]; BODY.forEach(b=>{ const g=grp[grp.length-1]; if(g && b[1]-g[0][1]<=6) g.push(b); else grp.push([b]); });
    grp.forEach((g,k)=>{ const X=g.reduce((t,b)=>t+x(b[1]),0)/g.length, ty=k%2?Y+26:Y-16;
      g.forEach(([l,cn])=>{ s+=`<circle cx="${x(cn).toFixed(1)}" cy="${Y}" r="7" style="fill:var(${cn>=90?'--bad':cn>=75?'--soil':'--ok'})"/>`; });
      s+=`<text x="${X.toFixed(1)}" y="${ty}" text-anchor="${X>560?'end':X<120?'start':'middle'}">${g.map(([l,cn])=>`${l} ${fmt0(cn)}`).join(', ')}</text>`; });
    $('k-cn').innerHTML=s; }
  $('k-cn-l').innerHTML = BODY.map(([l,cn])=>`<div class="uz-bar"><span>${l}</span><span class="b"><i style="width:${(100*(cn-50)/50).toFixed(0)}%;background:var(${cn>=90?'--bad':cn>=75?'--soil':'--ok'})"></i></span><span class="num">${fmt0(cn)}</span></div>`).join('')+`<p class="note" style="margin:0">Stupnice od 50 (vsákne se víc) do 100 (steče všechno).</p>`;
  const iaL=BODY.filter(([l,cn])=>cn<90).map(([l,cn])=>`${l} asi ${fmt0(Ia(cn))} mm`);
  $('k-cn-n').textContent=`Do jakého deště se při běžně vlhké půdě vsákne skoro všechno: ${iaL.join(', ')}; střecha a asfalt pouští vodu hned. Proto se opatření na polích projeví hlavně u lijáků.`;
  // napoveda: z poli, luk a lesu pri slabem desti skoro nic neodtece, zmeny hospodareni se neprojevi
  const kr=['orná půda','les','louky a pastviny'].map(k=>sk[k]).filter(Boolean), qKr=kr.reduce((t,o)=>t+o.q0,0), haKr=kr.reduce((t,o)=>t+o.ha,0);
  const malo = qKr < 0.02*haKr*1e4*P/1000;
  $('k-hint').hidden=!malo;
  if(malo) $('k-hint').innerHTML=`<b>Při dešti ${fmt0(P)} mm se na polích, loukách a v lese skoro všechno vsákne</b> nebo zůstane na rostlinách; po povrchu teče hlavně voda ze střech a silnic. Z polí začne voda stékat až u silnějšího deště, u průměrné půdy v území nad zhruba ${fmt0(IA_UZ)} mm. Změny na polích proto uvidíš u lijáku. <button type="button" class="linkbtn" data-dest="32.2">Přepnout na liják 32 mm</button>`;
  const G=K.usle.Gp_t_ha_rok['od_2026-07-01'];
  $('k-key').innerHTML = kcU(`${fmt0(Q0)} m³`,'--bad',`steče teď po povrchu z polí, luk, lesů a zastavěných ploch při dešti ${fmt0(P)} mm`)
    + kcU(`${fmt0(Q1)} m³`,'--water', dQ>0.5 ? `se změnami, tedy o ${fmt0(dQ)} m³ (${fmt(100*dQ/Math.max(1,Q0),1)} %) méně` : (dQ<-0.5 ? `se změnami, o ${fmt0(-dQ)} m³ víc` : `se změnami. Zkus posuvníky výš nebo silnější déšť.`))
    + (E0 ? kcU(`${fmt(E0/Math.max(1,HO),1)} t/ha`,'--soil',`půdy smyje déšť z orné půdy průměrně za rok${E1<E0-0.5?`, se změnami ${fmt(E1/Math.max(1,HO),1)} t/ha`:''}. Přípustné je ${G.ostatni} t/ha ✅.`) : '');
  $('k-limit').innerHTML = `<b>Jak se to počítá:</b> déšť ${fmt0(P)} mm na území spadne ${fmt0(H*1e4*P/1000)} m³ vody, většina se vsákne nebo zůstane na povrchu i teď. ${NKEY?`Jak moc je půda před deštěm nasycená, nevíme, proto se počítá vážený průměr: běžně vlhká půda (CN2) by dala ${fmt0(Q0s)} m³, nasycená (CN3) ${fmt0(Q0n)} m³; váha nasyceného stavu ${fmt(100*W3,0)} % vychází z toho, jaké průběhy deště jsou v Koryčanech u deště ${NKEY.replace('N','1x za ')} let typické a jak často jim předchází mokré dny (Kavka a kol. 2023 ✅, tab. 6). `:`U tohoto deště se počítá jen s běžně vlhkou půdou (CN2); rozpětí vlhká-nasycená ukážou lijáky. `}Čísla odtoku z tabulky Janeček a kol. 2012 (tab. 2.3) ✅⏳ a USDA TR-55, metoda SCS-CN, buňky 5 m. Stav ploch „teď“ je výchozí předpoklad tabulky (orná = obilniny, špatný stav; les střední), ne terénní průzkum. Zatravnění údolnic bere buňky orné půdy, kam stéká aspoň 1 ha (DMR 5G). ${E0?`<br><b>Eroze (USLE, orientačně):</b> teď ${fmt0(E0)} t/rok z ${fmt0(HO)} ha orné půdy při obilninách (C 0,2), se změnami ${fmt0(E1)} t/rok. Přípustná ztráta od 1. 7. 2026 je ${G.ostatni} t/ha/rok ✅ (mělké půdy ${G.melke}). R faktor ${fmt0(RU)} (VÚMOP/ČHMÚ 2022 ✅), K podle HPJ a LS z DMR (Janeček 2012 ✅⏳), půdoochranné technologie C 0,1, vrstevnice P 0,65 / 0,9 (do / nad 7°), zatravnění C 0,01; délka svahu z terénu nezná meze a cesty, na dlouhých svazích nadsazuje. Závazný výpočet dělá kalkulačka VÚMOP.`:''} Zpomalení vlny a výpar se tu nepočítají.`;
}
['k-p04','k-p01','k-p06','k-p05','k-les','k-ttp','u-rain'].forEach(id=>document.getElementById(id).addEventListener('input',renderKrajina));
function kruh(lon,lat,rM){ const [X,Y]=Jadro.lonLatNaXY(lon,lat); const ring=[]; for(let k=0;k<24;k++){ const a=k/24*2*Math.PI; ring.push(Jadro.xyNaLonLat(X+rM*Math.cos(a), Y+rM*Math.sin(a))); } return ring; }
function odvodZMapy(lon,lat){
  if(jadroStav!=='ok'){ $('w-slope-n').textContent = jadroStav==='nacitam' ? '(rastry se ještě načítají, klikni za chvíli znovu)' : '(rastry se nepodařilo načíst - zadej sklon ručně)'; return; }
  const b = Jadro.lonLatNaBunku(lon,lat);
  if(!b){ $('w-slope-n').textContent='(mimo území dat)'; return; }
  let bunky = Jadro.bunkyPolygonu(kruh(lon,lat,15));
  if(PARC.vybrane.size){ bunky=[]; for(const k of PARC.vybrane){ const p=PARC.feats[k]; bunky=bunky.concat(Jadro.bunkyPolygonu(p.ring,p.diry)); } if(bunky.length<4) bunky=Jadro.bunkyPolygonu(kruh(lon,lat,15)); }
  PRITOK = PARC.vybrane.size ? Object.assign(Jadro.pritok(bunky), {cache:{}}) : null;
  const s15 = Jadro.statBunek(bunky);
  const s30 = Jadro.statBunek(Jadro.bunkyPolygonu(kruh(lon,lat,30)));
  const sklonPct = s15.sklon_prumer_pct!=null ? Math.round(s15.sklon_prumer_pct) : null;
  if(sklonPct!=null){ $('in-slope').value = sklonPct; $('w-slope').textContent = sklonPct; $('w-slope-n').textContent = PARC.vybrane.size ? `(DMR 5G, průměr vybraných parcel, ${s15.n_platnych} buněk 5 m)` : `(DMR 5G, průměr v okruhu 15 m; v bodě ${fmt(Jadro.sklonDeg(b.i)||0)}°)`; }
  const h = Jadro.hsp(b.i), zdr = Jadro.p.hsp_zdroj[b.i];
  if(h){ $('in-soil').value = 'ABCD'[h-1]; $('w-soil').innerHTML = `skupina ${HSPN[h]} <span class="note">(${zdr===3?'mapa půd VÚMOP 2026':zdr===2?'odhad z nejbližší plochy - ověř zkouškou vsaku':'z BPEJ (SPÚ) + Janeček 2012'})</span>`; }
  else $('w-soil').innerHTML = '- <span class="note">(bez dat, zadej podle zkoušky vsaku)</span>';
  const A = s30.plocha_ha*1e4 || 1;
  const sum = ks => ks.reduce((t,k)=>t+(s30.vyuziti_ha[k]||0),0)*1e4;
  const bud = sum([30,31]), zpev = sum([10,14,20,21,22,11]), zel = Math.max(0, A - bud - zpev);
  const top = Object.entries(s30.vyuziti_ha).sort((a,b)=>b[1]-a[1]).slice(0,3).map(([k,v])=>`${LEG[k]||k} ${Math.round(100*v*1e4/A)} %`).join(', ');
  $('w-okoli').innerHTML = `budovy ${Math.round(100*bud/A)} %, zpevněné a areály ${Math.round(100*zpev/A)} %, zeleň ${Math.round(100*zel/A)} % <span class="note">(${top}; ZABAGED, mřížka 5 m - jen nápověda)</span>`;
  recalc();
}


// ---------- pritok na pozemek shora (Jadro.pritok: zpetne D8 z DMR 5G nad vybranymi parcelami)
// prahy 🤔: pod 500 m2 se neukazuje; od 1 ha (nebo udolnice >= 1 ha v pozemku) klidne upozorneni - jako P05 "kam stéká aspoň 1 ha"
let PRITOK = null;
const PRITOK_MIN_HA = 0.05, PRITOK_UPOZ_HA = 1;
function pritokOdtok(Pmm, nkey){
  if(!PRITOK || !PRITOK.bunky.length || PRITOK.orez) return null;
  const k = Pmm+'|'+(nkey||''); if(PRITOK.cache[k]!=null) return PRITOK.cache[k];
  const st = Jadro.statBunek(PRITOK.bunky, Pmm, 2); if(!st.odtok) return null;
  const w3 = nkey && D.navrhove.podil_tvaru_pct[nkey] ? Jadro.vahaCN3(D.navrhove.podil_tvaru_pct[nkey], D.navrhove.qAPI) : 0;
  return PRITOK.cache[k] = st.odtok.objem_m3*(1-w3) + st.odtok.objem_m3_cn3*w3;
}
function pritokUroven(){
  if(!PRITOK) return 0;
  if(PRITOK.tok) return 3;
  if(PRITOK.udolnice || PRITOK.plocha_ha >= PRITOK_UPOZ_HA) return 2;
  return PRITOK.plocha_ha >= PRITOK_MIN_HA ? 1 : 0;
}
const plochaText = ha => ha >= 1 ? `${fmt(ha,1)} ha` : `${fmt0(Math.round(ha*1e4/50)*50)} m²`;
function renderPritok(i){
  const el=$('pz-pritok'), w=$('w-pritok'); const u=pritokUroven();
  if(!PRITOK){ el.innerHTML=''; if(w) w.innerHTML='- <span class="note">(po výběru parcel z výškopisu)</span>'; return; }
  const ha=PRITOK.plocha_ha, P=Math.round(i.rain*1000);
  if(w) w.innerHTML = u===0 ? 'skoro nic, pozemek je nahoře nebo na rovině' : (PRITOK.orez ? `z velké plochy (přes ${fmt0(ha)} ha)` : `z plochy asi ${plochaText(ha)}`)+' <span class="note">(DMR 5G, odhad)</span>';
  if(u===0){ el.innerHTML=''; return; }
  const v=pritokOdtok(P, i.nkey), v10=pritokOdtok(53.2,'N10');
  const kolik = v==null ? '' : (v<0.05 ? ` Při dešti ${P} mm se skoro všechna vsákne cestou.` : ` Při dešti ${P} mm by sem přiteklo asi <b>${fmt(v)} m³</b>.`)
    + (u<3 && v10!=null && P<53 && v10>=0.05 ? ` Při vzácném lijáku 53 mm (1x za 10 let) asi ${fmt0(v10)} m³.` : '');
  const pozn = '<div class="note">Odhad z výškopisu a mapy půd. Ulice, obrubníky, kanalizace a ploty v něm nejsou a mohou vodu poslat jinam. Je to nápověda, ne posudek.</div>';
  const proti = 'Pomoct může průleh nebo nízký val na horní hraně pozemku, který vodu zpomalí a nechá vsáknout, propustné plochy a vyvýšený práh u vstupů do domu.';
  if(u===1){ el.innerHTML = `<div class="pz-info"><b>Voda shora.</b> Na pozemek stéká voda i z okolí, z plochy asi ${plochaText(ha)} nad ním.${kolik}${pozn}</div>`; return; }
  const uvod = u===3
    ? `Pozemek leží v údolí, kudy teče potok nebo se slévá voda z velké plochy (${PRITOK.orez?'přes '+fmt0(ha):fmt0(ha)} ha nad ním). Při přívalu tu může voda téct i mimo koryto.`
    : `Zdá se, že přívalová voda ze svahu nad tebou může protékat přes tento pozemek (stéká sem voda z asi ${plochaText(ha)}).`;
  el.innerHTML = `<div class="pz-upoz"><b>Možná cesta přívalové vody.</b> ${uvod}${kolik} Doporučujeme s tou možností počítat a zvážit protiopatření. ${proti}${pozn}</div>`;
}

// ---------- Muj pozemek: pruvodce po krocich (varianta A)
const PZ = {step:1, manual:false};
const PZ_NEXT = ['', 'Dál: okapy a půda', 'Dál: co se děje při dešti', 'Dál: co můžu udělat', 'Dál: výsledek', 'Vybrat jiný pozemek'];
function pzReady(){ return PZ.manual || PARC.vybrane.size>0; }
function pzGo(n){
  n = Math.max(1, Math.min(5, n));
  if(n>1 && !pzReady()) return;
  const sec = document.getElementById('tab-pozemek'); const prev = PZ.step; PZ.step = n; sec.dataset.step = n;
  pzUI(); pzStav();
  setTimeout(()=>{ map.invalidateSize(); if(PARC.vybrane.size && PARC.zvyr){ try{ map.fitBounds(PARC.zvyr.getBounds(), {padding:[20,20], maxZoom:19}); }catch(e){} } }, 230);
  if(prev!==n){ const top = sec.getBoundingClientRect().top + scrollY - 8; if(scrollY>top) window.scrollTo({top, behavior:'auto'}); }
}
const PZ_HEAD = ['',
  ['Kolik vody ti uteče při dešti?', ok=>ok?'Vybráno. Patří k domu i zahrada na vlastní parcele? Klepni i na ni, pak pokračuj.':'Najdi svůj dům v mapě nebo podle adresy a klepni na něj.'],
  ['Střechy, dlažba a půda', ()=>'Tři rychlé otázky. Něco víme z map, ale kam vedou okapy, víš jen ty.'],
  ['Co se u tebe děje při dešti', ()=>'Vyber déšť. Uvidíš, kolik vody spadne na tvůj pozemek, kolik odteče a kolik se vsákne.'],
  ['Co můžeš udělat', ()=>'Klepni na to, co by u tebe šlo. Ukazatel nahoře ukáže, kolik deště pak udržíš doma.'],
  ['Tvůj výsledek', ()=>'Kolik vody tvoje volba udrží a co můžeš udělat dál.']];
function pzUI(){
  const ok = pzReady();
  document.querySelectorAll('.pz-prog button').forEach(b=>{ const k=+b.dataset.go; b.disabled = k>1 && !ok; b.classList.toggle('done', k<PZ.step); b.parentElement.classList.toggle('cur', k===PZ.step); if(k===PZ.step) b.setAttribute('aria-current','step'); else b.removeAttribute('aria-current'); });
  const h = PZ_HEAD[PZ.step]; document.getElementById('pz-h-k').textContent = `Krok ${PZ.step} z 5`; document.getElementById('pz-h-t').textContent = h[0]; document.getElementById('pz-h-l').textContent = h[1](ok);
  const nx = document.getElementById('pz-next'); nx.textContent = PZ_NEXT[PZ.step]; nx.disabled = PZ.step===1 && !ok;
}
document.getElementById('tab-pozemek').addEventListener('click', e=>{ const g=e.target.closest('[data-go]'); if(g && !g.disabled) pzGo(+g.dataset.go); });
document.getElementById('pz-next').addEventListener('click', ()=>{ if(PZ.step===5){ PARC.vybrane.clear(); prekresliVyber(); PZ.manual=false; pzGo(1); } else pzGo(PZ.step+1); });
document.getElementById('pz-back').addEventListener('click', ()=>pzGo(PZ.step-1));
document.getElementById('pz-manual').addEventListener('click', ()=>{ PZ.manual=true; document.getElementById('pz-detail').open=true; pzGo(2); recalc(); });


// ---------- Muj pozemek: otazky s tlacitky (nastavuji puvodni vstupy, vypocet beze zmeny)
const PZ_CHIPS = {
  'in-drain':[['100','všechny do kanalizace'],['75','3/4 do kanalizace'],['50','půl na půl'],['25','1/4 do kanalizace'],['0','všechny na zahradu'],['nevim','nevím']],
  'in-paved':[['0','skoro nic'],['20','cesta, malý dvůr (~20 m²)'],['60','dvůr a příjezd (~60 m²)'],['150','velký dvůr (~150 m²)']],
  'in-soil':[['A','velmi propustná, písek'],['B','propustná'],['C','spíš těžká'],['D','jíl, voda stojí']],
  'in-rain':[['10','běžný, 10 mm'],['20','silný, 20 mm'],['32.2','liják, 32 mm']],
};
document.querySelectorAll('.pz-chips').forEach(box=>{ const id=box.dataset.for;
  box.innerHTML = PZ_CHIPS[id].map(([v,l])=>`<button type="button" class="pz-chip" data-v="${v}" aria-pressed="false">${l}</button>`).join('');
  box.addEventListener('click', e=>{ const b=e.target.closest('.pz-chip'); if(!b) return; const el=document.getElementById(id); el.value=b.dataset.v; el.dispatchEvent(new Event('input',{bubbles:true})); });
});
function pzChipsSync(){ document.querySelectorAll('.pz-chips').forEach(box=>{ const v=String(document.getElementById(box.dataset.for).value); box.querySelectorAll('.pz-chip').forEach(b=>b.setAttribute('aria-pressed', String(b.dataset.v===v || (+b.dataset.v===+v && v!=='')))); }); }
document.getElementById('tab-pozemek').addEventListener('click', e=>{ const u=e.target.closest('[data-uz-moje]'); if(!u) return; e.preventDefault(); UZ.moje=true; const ur=document.getElementById('u-rain'); ur.value=document.getElementById('in-rain').value; document.querySelector('nav.tabs button[data-tab="uzemi"]').click(); ur.dispatchEvent(new Event('input')); window.scrollTo({top:0}); });
document.getElementById('tab-pozemek').addEventListener('click', e=>{ const t=e.target.closest('[data-tab-go]'); if(!t) return; e.preventDefault(); document.querySelector(`nav.tabs button[data-tab="${t.dataset.tabGo}"]`).click(); window.scrollTo({top:0}); });
// prevod pro predstavu (22. 10. 2026, uzivatel): pod 1 m³ konve 10 l, od 1 m³ jen m³ (vany zruseny - na zahrade se mysli v konvich)
const csd30 = s=>{const [y,m,d]=s.split('-'); return `${+d}. ${+m}.`;};
const KONVE = (m3, pre=' = ')=> m3>0.005 && m3<1 ? `${pre}${fmt0(m3*100)} ${(n=>n===1?'konev':n<5?'konve':'konví')(Math.round(m3*100))}` : '';
// cetnost: kolik dni za rok ma vic nez P mm (histogram dennich uhrnu CHMU Korycany 1991-2019)
const cetnost = P => { const H=D.srazky_hist; if(!H) return null; let n=0; for(let k=0;k<H.bin_mm.length;k++) if(H.bin_mm[k]-1>=P) n+=H.dni_za_rok[k]; return n; };
const RAIN_TXT = {'10':'běžný déšť, asi '+fmt0(cetnost(10)||17)+'x za rok','20':'silný déšť, asi '+fmt0(cetnost(20)||5)+'x za rok','32.2':'liják, jednou za 2 roky','53.2':'vzácný liják, jednou za 10 let','87':'extrémní liják, jednou za 100 let','26.2':'krátká bouřka, jednou za 5 let','93.5':'jako 12. 6. 2012 v Koryčanech'};
function pzRender(i, r, kept, keptYear, n){
  const $=id=>document.getElementById(id);
  pzChipsSync();
  const P = Math.round(i.rain*1000), rt = RAIN_TXT[$('in-rain').value] || '';
  // krok 1: prvni cislo hned po vyberu
  $('pz-teaser').innerHTML = !PARC.vybrane.size ? '' : (i.roof>0
    ? `<div class="pz-teaser pz-box"><span class="jb-kicker">První číslo</span><div class="note">Při dešti ${P} mm (${rt}) odteče ze střech na vybraných parcelách (${fmt0(i.roof)} m²)</div><div class="big num">${fmt(r.roofOut)} m³</div><div class="note">${r.roofOut<1?`To je ${fmt0(r.roofOut*100)} konví vody (konev 10 l). `:''}${BEZ_ZAHRADY(i)?'<b>Patří k domu i zahrada? Klepni i na ni.</b> ':''}Co se děje se zbytkem pozemku a co s tím jde udělat, ukážou další kroky.</div></div>`
    : `<div class="pz-teaser pz-box note">Na vybraných parcelách nejsou budovy. Klepni i na svůj dům, nebo pokračuj se zahradou.</div>`);
  // krok 2
  $('pz-manual-n').hidden = !(PZ.manual && !PARC.vybrane.size);
  $('pz-paved-n').textContent = `Zpevněné plochy v mapách nejsou, odhadni je. Teď počítám s ${fmt0(i.paved)} m², přesně v „Upřesnit čísla“.`;
  // krok 3: kolik spadne, kolik odtece, odkud
  const fall = r.total, pct = fall>0 ? Math.round(100*r.out/fall) : 0;
  const src = [['ze střechy',r.roofOut],['z dlažby a betonu',r.pavedOut],['ze zahrady',r.greenOut]].sort((a,b)=>b[1]-a[1])[0];
  const dest = i.drain==='kanal' ? (i.kan<1 ? `Voda z ${fmt0(i.kan*100)} % střechy teče do kanalizace a dál do potoka, zbytek už na zahradu.` : 'Voda z okapů teče do kanalizace a dál do potoka.') : i.drain==='pozemek' ? 'Okapy už vedou na zahradu, to je dobrý začátek - v kroku 4 uvidíš, jak tu vodu udržet.' : 'Kam vedou okapy, poznáš u paty svodu: když mizí v trubce v zemi, většinou je to kanalizace 🤔.';
  $('pz-rain-big').innerHTML = `<div class="pz-big pz-box"><span class="jb-kicker">Jeden déšť</span><div class="note">Při dešti ${P} mm (${rt}) spadne na tvůj pozemek (${fmt0(i.roof+i.paved+i.green)} m²)</div>
    <div><span class="big num">${fmt(fall)} m³</span> <span class="note">${KONVE(fall)}</span></div>
    <p>Z toho <b>${fmt(r.out)} m³ odteče</b> (${pct} %), zbytek se vsákne do zahrady.</p>
    <div class="pz-track" role="img" aria-label="odteče ${pct} %"><i class="away" style="width:${pct}%"></i><i class="kept" style="width:${100-pct}%"></i></div>
    <div class="legend"><span><b style="background:var(--bad)"></b>odteče</span><span><b style="background:var(--water)"></b>vsákne se</span></div>
    <p>${src[1]>0.05?`Nejvíc odteče ${src[0]} (${fmt(src[1])} m³). `:''}${dest} ${i.green>0?`Trávník při dešti do ${fmt0(r.g.Ia_mm)} mm vsákne všechno.`:''}</p></div>`;
  $('pz-year').innerHTML = `Za celý rok (v průměru naprší ${fmt0(K.srazky_rocni_mm.hodnota)} mm) odteče ze střech a dlažby asi <b>${fmt0(r.yearRoof+r.yearPaved)} m³</b>${r.yearGreen!=null?`, ze zahrady ${fmt0(r.yearGreen)} m³`:''}.`;
  // krok 3: skutecny dest za poslednich 30 dni
  const p30 = posl30(i, chosen);
  $('pz-30').innerHTML = !p30 ? '' : (p30.n ? `<div class="pz-30 pz-box"><span class="jb-kicker">Skutečně u tebe, posledních 30 dní</span><p>Od ${csd30(p30.od)} do ${csd30(p30.do)} napršelo <b>${fmt0(p30.P)} mm</b>, pršelo ${p30.n} ${p30.n===1?'den':p30.n<5?'dny':'dní'} (nejvíc ${csd30(p30.max[0])}: ${fmt(p30.max[1])} mm). Z tvého pozemku při nich odteklo asi <b>${fmt(p30.out)} m³</b>${p30.roof>0.05&&i.drain==='kanal'?`, z toho ${fmt(p30.roof)} m³ ze střechy rovnou do kanálu`:''}. ${p30.out<1?`To je ${fmt0(p30.out*100)} konví vody na zálivku.`:''}</p><p class="note">Předběžná měření ČHMÚ.</p></div>`
    : `<div class="pz-30 pz-box"><span class="jb-kicker">Skutečně u tebe, posledních 30 dní</span><p>Od ${csd30(p30.od)} do ${csd30(p30.do)} nepršelo víc než 1 mm za den, nic neodteklo. Zahrada žije ze zásoby v půdě.</p></div>`);
  // krok 5: motivacni vysledek
  $('scale').hidden = !(kept>0.05);
  setTimeout(pzStav, 0);
  $('summary').innerHTML = kept>0.05
    ? `<div class="motiv"><div>Tvoje volba udrží doma</div><div class="big num">${fmt(kept)} m³</div><p>z každého deště ${P} mm (${rt})${KONVE(kept,', to je ')}, které neodtečou ${i.drain==='kanal'?'do kanalizace':'pryč'}. Za rok ${fmt0(keptYear)} m³.${p30&&p30.n?` Za posledních 30 dní (${fmt0(p30.P)} mm skutečného deště) by zůstalo ${fmt(p30.kept)} m³${KONVE(p30.kept)}.`:''}</p><div class="mot-a"><a href="#" data-uz-moje="1">Co kdyby to udělali i ostatní? →</a><a href="#" data-tab-go="uzemi">Co může obec a celé území →</a><a href="#" data-tab-go="katalog">Všechna opatření →</a><a href="#" data-share="1">Poslat odkaz</a></div></div><div class="pz-shared note" id="pz-shared">Odkaz obsahuje čísla vybraných parcel a tvoje odpovědi. Nikam se neukládá, pošleš ho jen ty.</div>`
    : `<div class="callout">Zatím jsi nevybral žádné opatření, které vodu zadrží. Vrať se <button type="button" class="linkbtn" data-go="4">ke kroku 4</button>.</div>`;
}

// ---------- hledani adresy nebo parcely: vyhledavaci sluzba RUIAN (CUZK, GeocodeSOE; overeno 21. 10. 2026)
const RUIAN = 'https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/Vyhledavaci_sluzba_nad_daty_RUIAN/MapServer/exts/GeocodeSOE';
const MISTNI = ['Koryčany','Blišice','Jestřabice','Lískovec','Mouchnice'];
const pzMsg = t => { document.getElementById('pz-search-n').textContent = t; };
let pzSugT = null, pzSugN = 0, pzSugList = [];
async function pzHledej(q){
  const qs = [q]; if(!MISTNI.some(m=>q.toLowerCase().includes(m.toLowerCase().slice(0,4)))) qs.push(q+' Koryčany');
  const out = [];
  for(const t of qs){
    const j = await (await fetch(RUIAN+'/suggest?text='+encodeURIComponent(t)+'&f=json')).json();
    (j.suggestions||[]).forEach(x=>{
      if(!['AdresniMisto','ParcelaDefinicniBod','Ulice'].includes(x.type)) return;
      if(!MISTNI.some(m=>x.text.includes(m))) return;
      if(x.type==='AdresniMisto' && !/76805|68333/.test(x.text)) return;   // PSC Korycan a Mouchnic (jine Liskovce pryc)
      if(!out.some(y=>y.magicKey===x.magicKey)) out.push(x);
    });
  }
  return out.slice(0,6);
}
function pzSugRender(list){
  pzSugList = list; const box = document.getElementById('pz-sug');
  const typ = {AdresniMisto:'adresa', ParcelaDefinicniBod:'parcela (k. ú. a číslo)', Ulice:'ulice'};
  box.innerHTML = list.map((x,k)=>`<button type="button" data-sug="${k}">${x.text} <small>${typ[x.type]||''}</small></button>`).join('');
  box.hidden = !list.length;
}
document.getElementById('pz-adr').addEventListener('input', e=>{
  const q = e.target.value.trim(); clearTimeout(pzSugT);
  if(q.length<3){ pzSugRender([]); pzMsg(''); return; }
  pzSugT = setTimeout(async()=>{ const n=++pzSugN; try{ const l=await pzHledej(q); if(n!==pzSugN) return; pzSugRender(l); pzMsg(l.length?'':'Nic nenalezeno v Koryčanech a okolí. Zkus ulici a číslo domu, nebo najdi dům v mapě.'); }catch(err){ pzMsg('Vyhledávání ČÚZK teď neodpovídá. Najdi dům přímo v mapě.'); } }, 350);
});
async function pzNajdi(x){
  pzSugRender([]); document.getElementById('pz-adr').value = x.text;
  try{
    const j = await (await fetch(RUIAN+'/findAddressCandidates?SingleLine='+encodeURIComponent(x.text)+'&magicKey='+encodeURIComponent(x.magicKey)+'&outSR=4326&maxLocations=1&f=json')).json();
    const c = (j.candidates||[])[0]; if(!c){ pzMsg('Místo se nepodařilo najít. Najdi dům v mapě.'); return; }
    const lat=c.location.y, lon=c.location.x;
    if(x.type==='Ulice'){ map.setView([lat,lon],18); pzMsg('Ulice nalezena. Klepni v mapě na svůj dům.'); return; }
    const p = najdiParcelu(lon,lat);
    if(!p){ map.setView([lat,lon],17); pzMsg('Tohle místo je mimo území modelu (povodí Kyjovky a Stříbrníku v Koryčanech po jez před Mouchnicemi).'); return; }
    map.setView([lat,lon],19);
    if(!PARC.vybrane.has(p.k)) map.fire('click',{latlng:L.latLng(lat,lon)});
    pzMsg(PARC.vybrane.size===1 ? 'Našel jsem to. Má zahrada vlastní parcelu? Klepni i na ni.' : '');
  }catch(err){ pzMsg('Vyhledávání ČÚZK teď neodpovídá. Najdi dům přímo v mapě.'); }
}
document.getElementById('pz-sug').addEventListener('click', e=>{ const b=e.target.closest('[data-sug]'); if(b) pzNajdi(pzSugList[+b.dataset.sug]); });
document.getElementById('pz-search').addEventListener('submit', async e=>{ e.preventDefault(); const q=document.getElementById('pz-adr').value.trim(); if(q.length<3) return;
  try{ const l = pzSugList.length ? pzSugList : await pzHledej(q); if(l.length) pzNajdi(l[0]); else pzMsg('Nic nenalezeno v Koryčanech a okolí. Najdi dům v mapě.'); }catch(err){ pzMsg('Vyhledávání ČÚZK teď neodpovídá. Najdi dům přímo v mapě.'); } });
// ---------- Jsem tady: poloha telefonu, jen pro posun mapy (nikam se neposila)
let pzGpsKruh = null;
document.getElementById('pz-gps').addEventListener('click', ()=>{
  if(!navigator.geolocation){ pzMsg('Tenhle prohlížeč polohu neumí. Najdi dům v mapě.'); return; }
  pzMsg('Zjišťuji polohu...');
  navigator.geolocation.getCurrentPosition(pos=>{
    const {latitude:lat, longitude:lon, accuracy:acc} = pos.coords;
    if(pzGpsKruh) pzGpsKruh.remove(); pzGpsKruh = L.circle([lat,lon],{radius:Math.max(acc,5),color:'#2d7fb8',weight:1,fillOpacity:.1,interactive:false}).addTo(map);
    map.setView([lat,lon],19);
    pzMsg(najdiParcelu(lon,lat) ? `Jsi tady zhruba (přesnost ±${Math.round(acc)} m). Klepni na svůj dům.` : 'Podle polohy jsi mimo území modelu. Najdi dům v mapě nebo podle adresy.');
  }, ()=>pzMsg('Polohu se nepodařilo zjistit (prohlížeč ji nepovolil nebo nemá signál). Najdi dům v mapě nebo podle adresy.'), {enableHighAccuracy:true, timeout:12000, maximumAge:60000});
});
// ---------- stav v odkazu (#pozemek?...): parcely (k. u. + cislo), odpovedi, opatreni, krok. Nic se neuklada.
function pzStav(){
  if(PZ.restoring || document.getElementById('tab-pozemek').classList.contains('hidden-tab')) return;
  const $=id=>document.getElementById(id), q=new URLSearchParams();
  q.set('k', PZ.step);
  const p=[...PARC.vybrane].map(k=>{ const x=PARC.feats[k].f.properties; return x.ku_kod+':'+x.cislo; });
  if(p.length) q.set('p', p.join(',')); else if(PZ.manual){ q.set('r',$('in-roof').value); q.set('g',$('in-green').value); }
  else { if(location.hash.startsWith('#pozemek?')) try{ history.replaceState(null,'','#pozemek'); }catch(e){} return; }
  q.set('o',$('in-drain').value); q.set('z',$('in-paved').value); q.set('s',$('in-soil').value); q.set('d',$('in-rain').value); q.set('m',[...chosen].join('.'));
  try{ history.replaceState(null,'','#pozemek?'+q.toString()); }catch(e){}
}
async function pzObnov(){
  const h = location.hash; if(!h.startsWith('#pozemek')) return;
  document.querySelector('nav.tabs button[data-tab="pozemek"]').click();
  const q = new URLSearchParams(h.split('?')[1]||''); if(![...q.keys()].length) return;
  const $=id=>document.getElementById(id); PZ.restoring = true;
  for(let t=0; t<150 && (!PARC.feats.length || jadroStav==='nacitam'); t++) await new Promise(r=>setTimeout(r,100));
  (q.get('p')||'').split(',').filter(Boolean).forEach(id=>{ const i=id.indexOf(':'), ku=id.slice(0,i), c=id.slice(i+1); const p=PARC.feats.find(p=>p.f.properties.ku_kod===ku && p.f.properties.cislo===c); if(p) PARC.vybrane.add(p.k); });
  if(PARC.vybrane.size){ prekresliVyber(); const c=PARC.zvyr.getBounds().getCenter(); odvodZMapy(c.lng,c.lat); $('w-pos').innerHTML='<span class="note">podle vybraných parcel</span>'; }
  else if(q.get('r')!=null){ PZ.manual=true; $('in-roof').value=q.get('r'); $('in-green').value=q.get('g')||0; }
  if(q.get('o')) $('in-drain').value=({kanal:'100',pozemek:'0'})[q.get('o')]||q.get('o'); if(q.get('s')) $('in-soil').value=q.get('s'); if(q.get('d')) $('in-rain').value=q.get('d');
  if(q.get('z')!=null){ $('in-paved').value=q.get('z'); $('in-paved').dispatchEvent(new Event('input')); }
  if(q.has('m')) chosen = new Set(q.get('m').split('.').filter(Boolean));
  PZ.restoring = false; recalc(); pzGo(+q.get('k')||1);
}
document.querySelectorAll('nav.tabs button').forEach(b=>b.addEventListener('click',()=>{ if(b.dataset.tab!=='pozemek' && location.hash.startsWith('#pozemek')){ try{ history.replaceState(null,'',location.pathname+location.search); }catch(e){} } }));
document.getElementById('tab-pozemek').addEventListener('click', async e=>{ const a=e.target.closest('[data-share]'); if(!a) return; e.preventDefault(); pzStav(); const url=location.href, box=document.getElementById('pz-shared');
  try{ if(navigator.share){ await navigator.share({title:'Voda na mém pozemku - Koryčany', url}); return; } }catch(err){ if(err && err.name==='AbortError') return; }
  try{ await navigator.clipboard.writeText(url); box.textContent='Odkaz je zkopírovaný, vlož ho do zprávy. Obsahuje čísla vybraných parcel a tvoje odpovědi.'; }
  catch(err){ box.innerHTML='Zkopíruj si odkaz: <input readonly value="'+url.replace(/"/g,'&quot;')+'" aria-label="Odkaz">'; box.querySelector('input').select(); } });

document.getElementById('pz-known-x').addEventListener('click', e=>{ const k=e.target.closest('.pz-known'); const on=k.classList.toggle('ukaz'); e.target.setAttribute('aria-expanded', String(on)); e.target.textContent = on ? 'skrýt' : 'podrobnosti'; });
// ---------- vstupy
const $ = id=>document.getElementById(id);
// svody: podil strechy svedeny do kanalizace (0-1); 'nevim' se pocita jako vse do kanalizace. drain = slovni stav pro texty a stare vetve.
const kanP = i => i.kan!=null ? i.kan : (i.drain==='pozemek' ? 0 : 1);
const svodyTxt = i => { const k=Math.round(kanP(i)*100); return i.drain==='nevim' ? 'nevíš kam' : k>=100 ? 'do kanalizace' : k<=0 ? 'na zahradu' : `z ${k} % do kanalizace`; };
function inputs(){
  const dv=$('in-drain').value, kan=dv==='nevim'?1:(+dv||0)/100;
  return {roof:+$('in-roof').value||0, paved:+$('in-paved').value||0, pavedType:$('in-pavedtype').value, green:+$('in-green').value||0,
          kan, drain: dv==='nevim'?'nevim':kan<=0?'pozemek':'kanal', slope:+$('in-slope').value||0, soil:$('in-soil').value, rain:+$('in-rain').value/1000, greenType:$('in-greentype').value, nkey:$('in-rain').selectedOptions[0]?.dataset.n||null};
}
// ---------- jádro: odtok
// zelena plocha: SCS-CN (ne soucinitel) - mala srazka se vsakne cela (Ia = 0,2 S), vetsi odteka podle pudy (HSP A-D) a sklonu
// CN2 podle Janecek 2012 / TR-55 (cn_tabulka, trida zahrada). Sklon do CN nevstupuje (ceske metodiky ho nemaji; zahranicni upravy
// Sharpley & Williams 1990, Huang 2006 jsou kalibrovane jinde a v CR neoverene) - rozhodnuti 21. 10. 2026; sklon se resi jen u vhodnosti opatreni.
function cnZahrada(i){ const t=D.cn_tabulka['7']; const v=t.varianty[i.greenType]||t.varianty[t.vychozi]; const cn2=v[i.soil]; return {cn2, cn2s:cn2, cn3s:Jadro.cnProIPS(cn2,3)}; }
function qmmP(P, cn){ if(!cn) return 0; const S=25400/cn-254, Ia=0.2*S; return P<=Ia?0:(P-Ia)*(P-Ia)/(P-Ia+S); }
function greenRunoff(i){ const c=cnZahrada(i); const P=i.rain*1000; const w3 = i.nkey && D.navrhove.podil_tvaru_pct[i.nkey] ? Jadro.vahaCN3(D.navrhove.podil_tvaru_pct[i.nkey], D.navrhove.qAPI) : 0;
  const q2=qmmP(P,c.cn2s), q3=qmmP(P,c.cn3s), q=q2*(1-w3)+q3*w3; const Ia=0.2*(25400/c.cn2s-254);
  let year=null; const H=D.srazky_hist; if(H){ let mm=0; for(let k=0;k<H.bin_mm.length;k++){ mm+=H.dni_za_rok[k]*qmmP(H.bin_mm[k]-0.5,c.cn2s); } year=i.green*mm/1000; }
  return {...c, w3, q_mm:q, q2_mm:q2, q3_mm:q3, Ia_mm:Ia, out:i.green*q/1000, year}; }
// nepropustne plochy: soucinitel C (CSN 75 9010) x (P - 1 mm); 1 mm = pocatecni ztrata smacenim a prohlubnemi, odpovida Ia pri CN 98 (TR-55: 0,2 S = 1,04 mm)
const IA_NEPROPUSTNE_MM = 1.0;
function rocniNepropustne(){ const H=D.srazky_hist; if(!H) return RAIN_Y; let mm=0; for(let k=0;k<H.bin_mm.length;k++) mm+=H.dni_za_rok[k]*Math.max(0,H.bin_mm[k]-0.5-IA_NEPROPUSTNE_MM); return mm/1000; }
const RAIN_Y_NEPR = rocniNepropustne(); // m/rok, co z nepropustne plochy opravdu odtece (cca 510 mm z 632)
function runoff(i){
  const cR=1.0, cP=coef(i.pavedType,i.slope), g=greenRunoff(i);
  const Pef=Math.max(0, i.rain-IA_NEPROPUSTNE_MM/1000);
  const roofOut = i.roof*Pef*cR, pavedOut=i.paved*Pef*cP, greenOut=g.out;
  const total=(i.roof+i.paved+i.green)*i.rain;
  return {cR,cP,cG:g.q_mm/(i.rain*1000||1),g,roofOut,pavedOut,greenOut,out:roofOut+pavedOut+greenOut,total,
          yearRoof:i.roof*RAIN_Y_NEPR*cR, yearPaved:i.paved*RAIN_Y_NEPR*cP, yearGreen:g.year};
}
// ---------- jádro: účinky opatření (jen typ vzorec/hodnota; zbytek kvalitativně)
// vrací {dV: m³ zadržené při zvoleném dešti, dYear: m³/rok, text, fit:true|string důvod nevhodnosti, needs:[]}
const EFF = {
  S02(i,r){ const k=kanP(i), fit = k<=0 ? 'svody už vedou na pozemek' : true;
    return {dV:0,dYear:0,enabler:true,fit, text:`Sám nezadrží nic, ale otevře cestu pro zahradu a nádrž: ze střechy jde ${fmt(r.roofOut*k)} m³ na jeden déšť (${fmt0(r.yearRoof*k)} m³/rok) ${i.drain==='nevim'?'někam':'do kanalizace'}${k>0&&k<1?' (zbytek střechy už teče na pozemek)':''}.`}; },
  Z01(i,r){ const fit = (i.soil==='D') ? 'půda D (jíl) - voda by stála, zvaž tůň Z02' : (i.slope>5 ? 'sklon nad 5 % - zvaž průleh Z03' : true);
    const A=(i.roof+i.paved); const lo=0.10*A, hi=0.20*A; const V=hi*0.25; // vzdutí 0,25 m
    const dV=Math.min(V, r.roofOut+r.pavedOut); const dYear=Math.min(hi*0.25*20, r.yearRoof+r.yearPaved); // 🤔 kapacita za rok ~ 20 naplnění
    return {dV,dYear:r.yearRoof+r.yearPaved,fit,needs:['S02'],
      text:`Záhon ${fmt0(lo)}-${fmt0(hi)} m² (10-20 % napojené plochy ✅⏳ Praha 2009, MENDELU 2022), vzdutí do 25 cm = pojme ${fmt(V)} m³ najednou. Zadrží ${fmt(dV)} m³ z tohoto deště; za rok zasákne až ${fmt0(r.yearRoof+r.yearPaved)} m³ místo kanalizace.`}; },
  Z10(i,r){ const fit = (i.soil==='C'||i.soil==='D') ? 'půda '+i.soil+' - vsak příliš pomalý (ČSN: kf > 1e-5 m/s)' : true;
    return {dV:r.roofOut,dYear:r.yearRoof,fit,needs:['S02'],text:`Štěrkové těleso nebo bloky na déšť 1x za 5 let: ${fmt(i.roof*0.0442)} m³ návrhový objem; zasákne celý odtok ze střechy (${fmt(r.roofOut)} m³ teď, ${fmt0(r.yearRoof)} m³/rok). Prázdné do 72 h, 1 m nad podzemní vodou, 5 m od domu ✅ ČSN 75 9010.`}; },
  S01(i,r){ const V=1.0; const dV=Math.min(V,r.roofOut); return {dV,dYear:Math.min(V*25, r.yearRoof),fit:true,needs:['S02'],
      text:`Nádrž 1 m³ (IBC 7 250 Kč ✅ Hornbach 18. 10. 2026) pojme ${fmt0(1000/Math.max(i.roof,1))} mm deště z tvé střechy; z tohoto deště zadrží ${fmt(dV)} m³. Nádrž 5 m³ (50 830 Kč bez montáže ✅) pojme ${fmt0(5000/Math.max(i.roof,1))} mm. Za rok využiješ jen to, co mezi dešti spotřebuješ (🤔 odhad ${fmt0(Math.min(V*25,r.yearRoof))} m³). Přepad veď do zahrady, ne do kanálu.`}; },
  Z04(i,r){ const cNew=coef('zatravnovaci_tvarnice',i.slope); const dV=i.paved*Math.max(0,i.rain-IA_NEPROPUSTNE_MM/1000)*(r.cP-cNew); const dYear=i.paved*RAIN_Y_NEPR*(r.cP-cNew);
    const fit = i.paved<=0 ? 'žádné zpevněné plochy' : (i.soil==='D' ? 'půda D - pod dlažbou se nevsákne' : true);
    return {dV,dYear,fit,text:`${fmt0(i.paved)} m² ${i.pavedType==='zatravnovaci_tvarnice'?'už jsou tvárnice':'-> zatravňovací tvárnice (C '+r.cP+' -> '+cNew+')'}: zasákne o ${fmt(dV)} m³ víc na tento déšť, o ${fmt0(dYear)} m³ za rok. Tráva je o 1-2 °C chladnější než dlažba ✅⏳ EPA 2008. Tvárnice 1 136 Kč/m² ✅ ÚÚR 2025.`}; },
  Z03(i,r){ const pu=(i===VZOR)?0:pritokUroven(), pv=pu?pritokOdtok(Math.round(i.rain*1000),i.nkey):null;
    const pt = pu ? ` Na horní hraně pozemku zachytí i část vody, která přitéká shora${pv!=null&&pv>=0.05?` (při tomto dešti asi ${fmt(pv)} m³)`:''}; ta se do čísla nepočítá, není z tvého pozemku.` : '';
    const fit = (i.slope<3 && !pu) ? 'sklon pod 3 % - průleh nemá co zachytávat' : (i.slope>15 ? 'sklon nad 15 % - riziko eroze, raději terasa' : (i.soil==='D'?'půda D - nevsákne':true));
    const V=Math.min(10*0.3, r.greenOut); return {dV:V,dYear:Math.min(10*0.3*20,r.yearGreen||0),fit,text:`Průleh 10 m × 0,3 m² zadrží ${fmt(10*0.3)} m³ povrchového odtoku z vlastní zelené plochy (odtéká z ní ${fmt(r.greenOut)} m³). Vliv na vlhkost půdy nekvantifikován 🤔.${pt}`}; },
  Z02(i,r){ const fit = (i.soil==='A'||i.soil==='B') ? 'půda '+i.soil+' propustná - tůň bez fólie neudrží vodu' : true;
    return {dV:1.0,dYear:null,fit,text:`Tůň 2×1 m, 0,5 m = 1 m³ (SPPK B02 001 ✅: hloubka 0,8-1 m, mělčiny ≥ polovina, břehy ≤ 1:3). Hlavní přínos je život v zahradě 🤔; část vody se odpaří (bez čísla). Bez hráze a mimo potok není vodní dílo ✅ § 55; do 300 m² ověřit na úřadě ORP.`}; },
  S03(i,r){ return {dV:r.roofOut*0.75,dYear:r.yearRoof*0.75,fit:'jen ploché a mírně šikmé střechy s nosností - ověřit statikem',
      text:`Zadrží ~75 % běžného deště, u přívalu >30 mm sníží odtok o 77-83 % ✅ Žilina 2024. Povrch o 5-7 °C chladnější než fólie. 1 000-2 500 Kč/m² ✅⏳ UJEP 2023. NZÚ 2026: 2 000 Kč/m² jen jako úvěr a jen se zateplením ✅.`}; },
  S04(i,r){ return {dV:0,dYear:0,fit:true,text:`Voda: nic. Horko: povrch střechy o 28-33 °C chladnější, uvnitř o 1,2-3,3 °C ✅⏳ EPA. Na vzduch v obci skoro bez vlivu (0,2-0,3 °C při 50 % střech) - do součtu za území se nepočítá.`}; },
  Z06(i,r){ return {dV:0,dYear:0,fit:true,text:`Voda: nic měřitelného. Horko: ve stínu stromu je pocitově o 8-11 °C chladněji, vzduch jen o 0,4-2 °C ✅ CzechGlobe/UPOL 2018; povrch stěny ve stínu o 11-25 °C ✅⏳ EPA. Strom 1 775-6 100 Kč ✅ ÚÚR 2025. Pozor na sítě a odstup od plotu.`}; },
  Z05(i,r){ return {dV:0,dYear:0,fit:true,text:`Výpar z půdy nižší o cca třetinu až polovinu (17-79 % ✅ Irrigation Science 2024; slámový mulč ≥ 50 % ✅ DWD Lipsko 2012-2014, mokrý mulč nepomáhá). Organická hmota zvýší zásobu vody jen o 1,2 mm/100 mm na 1 % uhlíku ✅ metaanalýza 2018, na jílu nejméně. Do součtu vody za obec se nepočítá, na záhonech to poznáš.`}; },
  Z07(i,r){ return {dV:0,dYear:0,fit:true,text:`Vítr za plotem nižší o ~70 % do vzdálenosti 5 výšek, o 50 % do 10 výšek ✅⏳ UNL. Živý plot 2 m chrání pás 20-40 m. Výpar v mm nedohledán - ukazujeme plochu, ne litry.`}; },
  Z08(i,r){ return {dV:0,dYear:0,fit:true,text:`Vlhkost půdy nekvantifikována 🤔. Druhová pestrost: fázovaná seč ponechá 10-20 % neposečeno (SPPK D02 004 📄); nepravidelně kosené plochy o 20 % chudší ✅ Chytrá 2024. 0 Kč.`}; },
  Z09(i,r){ return {dV:0,dYear:0,fit:true,text:`Voda: nic. Horko: stěna pod popínavkou o 6,5-7 °C chladnější (jih, západ) ✅ Toronto 2021, při husté zeleni až o 15 °C 📄. Ochladí zeď a pokoj, ne ulici.`}; },
  Z11(i,r){ return {dV:0,dYear:0,fit:true,needs:['S01'],text:`Šetří pitnou vodu; úspora kapkové závlahy proti postřiku pro naše zahrady nedohledána 🤔. Olla (zalévací hliněná nádoba) je podle AZ1911 zhruba rovnocenná kapce.`}; },
  Z12(i,r){ return {dV:0,dYear:0,fit:true,text:`Voda ke kořenům pod povrchem: úspora 50-70 % proti zálivce konví 📄 (aridní pokus, výrobce); u nás neměřeno. Ze dvou květináčů a silikonu za víkend. Roeschwoog 2022, Ixelles 2023 ✅. Vsak ani odtok neřeší.`}; },
  Z13(i,r){ return {dV:0,dYear:0,fit:(i.soil==='D'?'půda D - jen s výměnou substrátu, zvaž Z08':true),text:`Trvalky ze stepi místo zalévaného trávníku: po zapojení bez zálivky, údržba 2-6 min/m²/rok ✅ LWG Veitshöchheim 2021. Úspora v litrech nedohledána. Štěrk se v létě hřeje - stín to nenahradí.`}; },
  S05(i,r){ return {dV:0,dYear:0,fit:true,text:`Voda ze sprchy na trvalky a stromy: úspora pitné vody na zahradu 33-59 % ✅ Austrálie 2020 (3 domy). V ČR bez závazných limitů ✅ SZÚ 2022: ne na zeleninu, ne z pračky a kuchyně. Vodu v krajině nepřidá.`}; },
  S06(i,r){ const osoby=4, V=5.0, rok=osoby*0.022*365; const dV=Math.max(0,Math.min(V,r.roofOut)-1.0); const dYear=Math.min(rok,r.yearRoof);
    return {dV,dYear,fit:(i.roof<40?'střecha pod 40 m² - nádrž na WC se nenaplní':true),needs:['S01','S02'],text:`Nádrž 5 m³ na WC bere vodu každý den (🤔 4 osoby × 17-26 l = ${fmt0(osoby*0.017*365)}-${fmt0(osoby*0.026*365)} m³/rok; WC je 20-30 % spotřeby ✅ Praha 14, Bielsko-Biała 2019). Proti nádrži 1 m³ zadrží navíc ${fmt(dV)} m³ z tohoto deště, za rok nahradí až ${fmt0(dYear)} m³ pitné vody. V suchém létě dojde za 1-3 týdny 🤔.`}; },
};
// T07 jen v Můj pozemek (v katalogu je T07 rybník a poldr v krajině - tam platí ručně psané hlavní číslo)
EFF.T07 = function(i,r){
  const An = Math.max(6, Math.min(40, Math.round(0.05*i.green))), h = 0.3, V = An*h;   // 🤔 5 % zahrady, 0,3 m volného prostoru nad hladinou
  const dV = Math.min(V, r.roofOut + r.pavedOut);
  const fit = i.green < 100 ? 'malá zahrada - stačí nádrž na dešťovou vodu (sud, IBC)' : true;
  const tok = i!==VZOR && PRITOK && PRITOK.tok, pu = i!==VZOR ? pritokUroven() : 0;
  const dno = (i.soil==='A'||i.soil==='B') ? `půda ${i.soil} je propustná, dno je potřeba utěsnit jílem nebo fólií` : `půda ${i.soil} vodu drží, často stačí jílové těsnění 🤔`;
  return {dV, dYear:null, fit, needs:['S02'], text:`Jezírko nebo malá nádrž asi ${fmt0(An)} m² se stálou vodou a ${fmt(h,1)} m volného prostoru nad hladinou pojme ${fmt(V)} m³ z každého deště 🤔; z tohoto deště zadrží ${fmt(dV)} m³ ze střechy a dvora. Mezi dešti se prostor vyprázdní výparem a pomalým odtokem, proto číslo za rok neuvádíme. Dno: ${dno}. Přepad svést na vlastní zahradu nebo do průlehu, ne k sousedům.${pu>=2?' Pozemek je v možné cestě přívalové vody: nádrž umísti stranou od ní, aby ji voda ze svahu nezanesla bahnem.':''}${tok?' U potoka: nádrž mimo koryto, napájená jen ze střechy. Zásah do koryta nebo odběr vody z potoka potřebuje souhlas vodoprávního úřadu 💻.':''} Zda je potřeba povolení (podle velikosti a hloubky), ověř na stavebním úřadě 💻. Cena: neověřena.`};
};
const ORDER_FALLBACK = 99;
// opatreni, ktera potrebuji kus zahrady (puda, zahon, strom); bez zahrady se presunou do "Nehodi se" s pobidkou
const ZAHRADNI = new Set(['Z01','Z02','Z03','Z05','Z06','Z07','Z08','Z10','Z11','Z12','Z13','S05','T07']);
const BEZ_ZAHRADY = i => i.green < 10;
function evalMeasures(i,r){
  const list = D.opatreni.filter(o=>(o.misto.some(m=>['Z','S'].includes(m))||o.id==='T07') && EFF[o.id]).map(o=>{
    const e = EFF[o.id](i,r); if(BEZ_ZAHRADY(i) && ZAHRADNI.has(o.id) && e.fit===true) e.fit='potřebuje zahradu - pokud k domu patří, označ ji v mapě';
    return Object.assign({o},e);
  });
  const fit = list.filter(x=>x.fit===true), unfit=list.filter(x=>x.fit!==true);
  fit.sort((a,b)=> (b.enabler?1e9:(b.dV/ b.o.pracnost)) - (a.enabler?1e9:(a.dV/a.o.pracnost)) );
  return {fit,unfit};
}
let chosen = new Set();   // od 22. 10. 2026 prázdné: ukazatel začíná na Kapce, opatření volí člověk
function cenaText(o){
  const c = o.ceny.filter(c=>c.hodnota!=null||c.rozsah); if(!c.length) return 'cena neověřena';
  const x=c[0]; const v = x.rozsah? `${fmt0(x.rozsah[0])}-${fmt0(x.rozsah[1])}` : fmt0(x.hodnota);
  const z = x.zdroj && D.zdroje[x.zdroj]; return `${v} ${x.jednotka}${x.rok?' ('+x.rok+(z?', '+ZN[z.znacka]:'')+')':''}`;
}
function kdeText(o){
  const pr=(o.priklady||[]); if(!pr.length && !o.prenositelnost && !o.rizika) return '';
  const li=pr.map(p=>`<li><b>${p.kde}</b>${p.kdy?' ('+p.kdy+')':''}: ${p.co}${p.mereno?`. <span class="note">Měřeno: ${p.mereno}.</span>`:'. <span class="note">Bez měření.</span>'} ${ZN[p.znacka]||''}${(p.zdroj||[]).map(z=>D.zdroje[z]?` <a class="src" href="${D.zdroje[z].url||'#'}" target="_blank" rel="noopener">[${D.zdroje[z].nazev.split(',')[0].split(':')[0].slice(0,50)}]</a>`:'').join('')}</li>`).join('');
  return `<details class="kde"><summary>${pr.length?'Kde to funguje ('+pr.length+')':'Přenositelnost a rizika'}</summary>${li?`<ul>${li}</ul>`:''}${o.prenositelnost?`<div class="note"><b>Přenositelnost do Koryčan:</b> ${o.prenositelnost}</div>`:''}${o.rizika?`<div class="note"><b>Rizika, co z toho neplyne:</b> ${o.rizika}</div>`:''}</details>`;
}

// ---------- výběr podle oblastí (OPATRENI-UX-ZADANI.md, 22. 10. 2026)
const KDE = {zahrada:{n:'Zahrada',d:'záhon, dvůr, sad',m:['Z']}, dum:{n:'Dům a střecha',d:'okapy, nádrž, fasáda',m:['S']}, obec:{n:'Obec a škola',d:'náměstí, ulice, veřejné budovy',m:['U','H']}, krajina:{n:'Krajina',d:'pole, louky, les, potok',m:['P','L','LES','T','C']}, mereni:{n:'Měř s námi',d:'škola, dobrovolníci',m:['M']}};
const CO = {sucho:{n:'Sucho',u:['I','R','W','E']}, prival:{n:'Příval a voda do kanálu',u:['Q','R','I','ER']}, horko:{n:'Horko',u:['CH','E']}, zivot:{n:'Život a voda v krajině',u:['B']}};
const PRAC = {1:'ruce a víkend',2:'dny, malá technika',3:'projekt a firma'};
const oblastiOp = o=>{const u=new Set([...o.ucinky.primarni,...o.ucinky.vedlejsi]); const r=new Set(); Object.entries(CO).forEach(([k,c])=>{if(c.u.some(x=>u.has(x))) r.add(k);}); if(o.misto.some(m=>['T','L','LES'].includes(m))) r.add('zivot'); return r;};
const kdeOp = o=> Object.keys(KDE).filter(k=>o.misto.some(m=>KDE[k].m.includes(m)) || KDE[k].m.includes(o.id.replace(/\d+$/,'')));
// vzorový pozemek pro katalog: 100 m² střecha, 50 m² dvůr, 250 m² zahrada, HSP B, 10 mm, svody do kanálu
const VZOR = {roof:100,paved:50,pavedType:'dlazba_piskove_spary',green:250,drain:'kanal',slope:3,soil:'B',rain:0.010,greenType:'zahrada',nkey:null};
const fmtN = x=> Number.isInteger(+x) ? (+x).toLocaleString("cs-CZ") : (+x).toLocaleString("cs-CZ",{maximumFractionDigits:1});
const SLOVO = {E:'snížení výparu o', CH:'ochlazení o', W:'úspora pitné vody', ER:'méně eroze o', I:'vsak', R:'zadrží', Q:'zpomalení odtoku', B:''};
function jednoCislo(o, co, i, r){
  // 1) spočtené z EFF (pozemek nebo vzor) - jen když vyjde víc než nula
  if(EFF[o.id] && i && !(o.id==='T07' && i===VZOR)){ const e=EFF[o.id](i,r); const y=e.dYear||0, v=e.dV||0;
    if(co==='sucho' && Math.round(y)>=1) return {t:`<b>za rok zůstane až ${fmt0(y)} m³</b> vody`, vzor:true};
    if(v>=0.05) return {t:`<b>z tohoto deště zadrží ${fmt(v)} m³</b>`, vzor:true};
    if(Math.round(y)>=1) return {t:`<b>za rok zůstane až ${fmt0(y)} m³</b> vody`, vzor:true}; }
  // 2) ručně napsaná hlavní věta z katalogu (build_opatreni.py HLAVNI_CISLO)
  const h=o.hlavni_cislo; if(h) return {t:(h.znacka?`<b>${h.text}</b>`:`<span class="note">${h.text}</span>`), vzor:false};
  return {t:`<span class="note">účinek doložen slovně, bez čísla</span>`, vzor:false};
}
const PRAC_IK = {1:'<span class="pr" title="ruce a víkend">●○○</span>',2:'<span class="pr" title="dny, malá technika">●●○</span>',3:'<span class="pr" title="projekt a firma">●●●</span>'};
function kdeButtons(id, state, cb){ $(id).innerHTML=Object.entries(KDE).map(([k,v])=>`<button aria-pressed="${state.has(k)}" data-k="${k}"><b>${v.n}</b><span>${v.d}</span></button>`).join('');
  $(id).querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true'; b.setAttribute('aria-pressed',on); on?state.add(b.dataset.k):state.delete(b.dataset.k); cb();})); }
function coButtons(id, state, cb){ $(id).innerHTML=Object.entries(CO).map(([k,v])=>`<button aria-pressed="${state.has(k)}" data-k="${k}">${v.n}</button>`).join('');
  $(id).querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true'; b.setAttribute('aria-pressed',on); on?state.add(b.dataset.k):state.delete(b.dataset.k); cb();})); }
const PZCO = new Set();
function coMatch(o, state){ if(!state.size) return true; const ob=oblastiOp(o); return [...state].some(k=>ob.has(k)); }
// dotace (25. 10. 2026): karta s odkazem a jednou vetou KDY, KOLIK, NA CO; stav podle data (po termínu se sám zavře)
const DNES_ISO = new Date().toISOString().slice(0,10);
const csdK = s=>{ const [y,m,d]=s.split('-'); return `${+d}. ${+m}. ${y}`; };
const progOtevreno = p => (p.stav==='otevreno' && (!p.do || p.do>=DNES_ISO) && (!p.od || p.od<=DNES_ISO)) || p.stav==='prubezne';
function progStav(p){
  if(p.stav==='vzdy') return ['ok','kdykoli'];
  if(p.stav==='mesto') return ['ok','každý rok, termíny na webu města'];
  if(p.stav==='nastroj') return ['','nástroj, ne dotace'];
  if(p.stav==='prubezne') return ['ok','průběžně'];
  if(p.stav==='otevreno' && p.od && p.od>DNES_ISO) return ['wip','otevře se '+csdK(p.od)];
  if(progOtevreno(p)) return ['ok', p.stav_text || (p.do ? 'otevřeno do '+csdK(p.do) : 'otevřeno')];
  return ['no','teď zavřeno'];
}
function finText(o){ return o.financovani.map(f=>{ const p=D.programy[f]; if(!p) return f; if(f==='vlastni') return 'vlastní peníze (bez byrokracie)'; if(p.stav==='ukonceno') return '';
  const n=p.url?`<a href="${p.url}" target="_blank" rel="noopener">${p.kratce||p.nazev}</a>`:(p.kratce||p.nazev), st=progStav(p)[1]; return `${n} (${st})`; }).filter(Boolean).join('; '); }
function povText(o){ return (CZ.povoleni[String(o.povoleni)]||'?')+(o.povoleni_pozn?' ('+o.povoleni_pozn+')':''); }
// zadrzeni vody na jednom pozemku pri zvolenych opatrenich (pouziva Muj pozemek i Cele uzemi v rezimu "jako muj pozemek")
function zadrzeni(i, r, ch){
  const ev = evalMeasures(i,r), k=kanP(i);
  // bez odpojeni svodu (S02) maji opatreni napojena na strechu k dispozici jen tu cast strechy, ktera uz tece na pozemek
  const evC = (k>0 && k<1 && !ch.has('S02')) ? Object.fromEntries(evalMeasures(i,{...r, roofOut:r.roofOut*(1-k), yearRoof:r.yearRoof*(1-k)}).fit.map(x=>[x.o.id,x])) : null;
  let kept=0, keptYear=0;
  ev.fit.forEach(x=>{ if(ch.has(x.o.id)){ const needsOK = !(x.needs||[]).length || (x.needs||[]).every(n=>ch.has(n) || (n==='S02'&&k<1));
    if(needsOK){ const y=(evC && (x.needs||[]).includes('S02') && evC[x.o.id]) || x; kept+=y.dV; keptYear+= (y.dYear||0);} } });
  kept=Math.min(kept,r.out); const yearOut=r.yearRoof+r.yearPaved+(r.yearGreen||0); keptYear=Math.min(keptYear,yearOut);
  return {ev, kept, keptYear};
}
// ---------- Muj pozemek krok 4: dlazdice s obrazkem, ukazatel "houby", skutecny dest 30 dni (22. 10. 2026, zpetna vazba z testu s obcanem)
// ikony: vlastni jednoduche piktogramy (SVG), zadne cizi obrazky
const IK = (() => {
  const d = (x,y,s=1)=>`<path class="w" d="M${x} ${y-4*s}C${x+3*s} ${y} ${x+3*s} ${y+2.5*s} ${x} ${y+2.5*s}C${x-3*s} ${y+2.5*s} ${x-3*s} ${y} ${x} ${y-4*s}Z"/>`;
  const zem = y=>`<path class="s" d="M2 ${y}h36"/>`;
  const dum = `<path d="M9 21v14h22V21"/><path d="M6 22L20 10l14 12"/>`;
  const S = {
    okap: `<path d="M3 9h21v4h3"/><path d="M27 13v15q0 4 4 4h4"/>${d(35,35.5,.7)}${zem(38)}<path d="M3 9v29" opacity=".35"/>`,
    sud: `<path d="M20 2v8"/><path d="M15 10h10"/><rect x="9" y="12" width="22" height="24" rx="3"/><rect class="w" x="10.5" y="22" width="19" height="12.5" rx="1.5" stroke="none"/><path d="M9 19h22M9 28h22" opacity=".6"/>`,
    zahon: `<path class="s" d="M2 22h7q11 12 22 0h7"/><path class="w" d="M12 24.5q8 6 16 0z" stroke="none"/><path class="g" d="M14 23V12M14 16q-4-1-5-5M14 15q4-1 5-5M26 23V14M26 18q-3 0-4-4M26 17q3 0 4-4"/>${d(20,6,.8)}`,
    vsak: `${zem(14)}<rect x="10" y="19" width="20" height="15" rx="1"/><g class="dot"><circle cx="14" cy="24" r="1.3"/><circle cx="20" cy="23" r="1.3"/><circle cx="26" cy="25" r="1.3"/><circle cx="16" cy="30" r="1.3"/><circle cx="23" cy="30" r="1.3"/></g><path class="ws" d="M20 2v10M16 8l4 4 4-4"/>`,
    dlazba: `<rect x="4" y="5" width="14" height="12" rx="1"/><rect x="22" y="5" width="14" height="12" rx="1"/><rect x="4" y="22" width="14" height="12" rx="1"/><rect x="22" y="22" width="14" height="12" rx="1"/><path class="g" d="M20 3v34M2 19.5h36"/>`,
    pruleh: `<path class="s" d="M2 8L15 19q5 5 10 0L38 30"/><path class="w" d="M16 20.5q4 4 8 0z" stroke="none"/><path class="g" d="M8 12l1-3M30 26l1-3M34 29l1-3"/>${d(10,30,.7)}`,
    tun: `<ellipse class="w" cx="18" cy="29" rx="15" ry="6" stroke="none"/><ellipse cx="18" cy="29" rx="15" ry="6"/><path class="g" d="M31 27V9M34 28V13M28 27v-9"/><rect class="gf" x="30" y="8" width="2" height="6" rx="1"/>`,
    zstrecha: `${dum}<path class="g" d="M4 20L20 6l16 14" stroke-width="3.5"/><path class="g" d="M11 13l-1-3M20 6.5V3M29 13l1-3"/>`,
    svstrecha: `${dum}<circle class="sun" cx="33" cy="6" r="3.5"/><path class="sun" d="M33 0v1M39 6h-1M37 2l-1 1"/><path class="ws" d="M26 8l-4 4M22 4l-3 3" opacity=".7"/>`,
    strom: `<circle class="gf" cx="20" cy="14" r="11" opacity=".85"/><circle class="g" cx="20" cy="14" r="11"/><path class="s" d="M20 25v10M20 30l-4-3"/><ellipse class="sh" cx="20" cy="36.5" rx="13" ry="2"/>`,
    mulc: `${zem(31)}<path class="s" d="M5 29l3-2M10 30l3-2M24 29l3-2M30 30l3-2M16 30l2-1"/><path class="g" d="M20 30V14M20 20q-5 0-7-6M20 18q5 0 7-6"/>`,
    plot: `<circle class="gf" cx="11" cy="25" r="7"/><circle class="gf" cx="21" cy="23" r="8"/><circle class="gf" cx="31" cy="25" r="7"/>${zem(33)}<path class="mut" d="M2 9h14M2 14h9M14 6l3 3-3 3"/>`,
    louka: `<path class="g" d="M8 37V22M15 37V17M22 37V24M29 37V15M34 37V25"/><circle class="fl" cx="8" cy="20" r="2.6"/><circle class="fl2" cx="15" cy="15" r="2.6"/><circle class="fl" cx="22" cy="22" r="2.4"/><circle class="fl2" cx="29" cy="13" r="2.6"/><circle class="fl" cx="34" cy="23" r="2.2"/>`,
    popinavky: `<rect x="5" y="4" width="20" height="32" rx="1"/><path d="M5 12h20M5 20h20M5 28h20M15 4v8M10 12v8M20 20v8M15 28v8" opacity=".35"/><path class="g" d="M31 37c-6-6 4-10-2-16s4-10-2-15"/><circle class="gf" cx="27" cy="27" r="2"/><circle class="gf" cx="31" cy="18" r="2"/><circle class="gf" cx="27" cy="11" r="2"/>`,
    kapka: `<path d="M3 11h34"/><path d="M10 11v3M20 11v3M30 11v3"/>${d(10,19,.7)}${d(20,19,.7)}${d(30,19,.7)}<path class="g" d="M10 36v-9M10 30q-3 0-4-3M20 36v-9M20 30q3 0 4-3M30 36v-9M30 30q-3 0-4-3"/>`,
    olla: `${zem(15)}<path d="M15 15v-3h10v3"/><path d="M14 15q-5 9 1 18h10q6-9 1-18"/><path class="w" d="M13.5 22q6.5 2 13 0q1 6-2 10h-9q-3-4-2-10z" stroke="none"/><path class="g" d="M6 15V7M6 10q-3 0-3-3M34 15V8M34 11q3 0 3-3"/>`,
    step: `<ellipse class="s" cx="11" cy="31" rx="7" ry="4"/><ellipse class="s" cx="28" cy="33" rx="6" ry="3"/><path class="g" d="M20 30V18M20 22l-4-4M20 22l4-4M33 27v-7M33 23l-3-3M7 24v-6M7 21l3-3"/><circle class="sun" cx="31" cy="7" r="4"/>`,
    sprcha: `<path d="M5 3h12v6"/><path d="M11 9h12l-2 4H13z"/>${d(13,20,.6)}${d(18,24,.6)}${d(16,30,.6)}<path class="ws" d="M22 31h8l-3-3M30 31l-3 3"/><path class="g" d="M35 37V25M35 29q-3 0-4-3M35 28q3 0 4-3"/>`,
    wc: `<rect x="9" y="3" width="16" height="10" rx="1.5"/>${d(17,8,.6)}<path d="M7 17h22c0 7-4 11-11 11S7 24 7 17z"/><path d="M13 28v8h10v-8"/>`,
    // katalog: nacrtky pro opatreni mimo zahradu (25. 10. 2026), stejny styl
    pas: `<path class="s" d="M3 11q17-6 34 0M3 18q17-6 34 0M3 35q17-6 34 0"/><path class="g" d="M3 26q17-6 34 0" stroke-width="5" opacity=".85"/><path class="g" d="M9 22l1-3M20 20l1-3M31 22l1-3"/>`,
    vetrolam: `<path class="mut" d="M2 10h9M2 16h6M8 7l3 3-3 3"/><circle class="gf" cx="19" cy="17" r="5"/><circle class="gf" cx="28" cy="13" r="6.5"/><circle class="gf" cx="36" cy="18" r="4"/><path class="s" d="M19 22v13M28 19v16M36 22v13"/>${zem(35)}`,
    cesta: `<path d="M12 38L17 3M27 38L22 3"/><path d="M19.5 34v-4M19.5 24v-4M19.5 14v-3" opacity=".45"/><path class="ws" d="M33 38L25 3" stroke-width="3"/><path class="g" d="M5 33l1-3M7 24l1-3M9 15l1-3"/>`,
    pramen: `<ellipse class="s" cx="13" cy="19" rx="9" ry="6"/><path class="s" d="M6 17q4-3 8 0" opacity=".6"/><path class="ws" d="M19 24q5 3 10 3t9 6" stroke-width="3"/>${d(24,13,.8)}<path class="g" d="M33 22V14M33 18q-3 0-3-3M6 34v-6M6 30q3 0 3-3"/>`,
    prehrazka: `<path class="s" d="M3 7L16 31h8L37 7"/><path class="w" d="M9.5 18h21l-6.5 12h-8z" stroke="none"/><path class="s" d="M8 18h24M10 22.5h20" stroke-width="3.2"/><path class="ws" d="M18 35q2 2 4 0"/>`,
    potok: `<path class="ws" d="M3 5c12 2 14 8 8 14s-2 12 10 14 12 2 16 3" stroke-width="4"/><path class="g" d="M28 11l1-3M33 13l1-3M6 30l1-3M11 35l1-3"/><circle class="gf" cx="31" cy="23" r="4"/>`,
    les: `<path class="gf" d="M11 4L3 21h16z"/><circle class="gf" cx="26" cy="14" r="8"/><path class="gf" d="M34 11l-5 12h10z"/><path class="s" d="M11 21v14M26 22v13M34 23v12"/>${zem(35)}`,
    nadrz: `<path class="w" d="M3 21h24l-2.5 12H3z" stroke="none"/><path class="ws" d="M3 21h24"/><path class="s" d="M2 34h23l4.5-17h3.5l4.5 17"/><path class="g" d="M8 17v-6M13 17v-8"/>`,
    srazkomer: `<path d="M13 8h14l-3 6h-8z"/><rect x="15" y="14" width="10" height="20" rx="1.5"/><path class="w" d="M16.5 25h7v7.5h-7z" stroke="none"/><path d="M15 20h3M15 26h3" opacity=".6"/>${d(20,3,.6)}${d(31,7,.6)}${d(9,6,.6)}${zem(36)}`,
    studna: `<path d="M6 13L20 5l14 8"/><path d="M10 13v6M30 13v6"/><rect x="8" y="19" width="24" height="16" rx="1"/><path d="M20 13v10"/><rect class="w" x="17" y="23" width="6" height="5" rx="1" stroke="none"/><path class="ws" d="M11 31h18" opacity=".8"/>`,
    teplomer: `<path d="M17 25V7a3 3 0 0 1 6 0v18"/><path class="fl" d="M18.5 24V14h3v10z"/><circle class="fl" cx="20" cy="29" r="5"/><circle cx="20" cy="29" r="5"/><circle class="sun" cx="33" cy="8" r="3.5"/><path class="sun" d="M33 1.5v1M38.5 8h-1M37 4l-1 1"/>`,
    stin: `<path d="M4 13l16-7 16 7z"/><path d="M8 13v23M32 13v23"/><ellipse class="sh" cx="20" cy="36" rx="14" ry="2.2"/><circle class="sun" cx="35" cy="4" r="2.5"/><path class="g" d="M14 36v-5M14 33q-2 0-3-2M26 36v-5M26 33q2 0 3-2"/>`,
    plan: `<path d="M5 9l10-4 10 4 10-4v26l-10 4-10-4-10 4z"/><path d="M15 5v26M25 9v26" opacity=".35"/><path class="ws" d="M8 27q6-11 12-5t12-12" stroke-width="2.5"/><circle class="fl2" cx="20" cy="22" r="2.2"/>`,
    mlha: `<path d="M3 17h9v-3h5v10h-5v-3H3"/><path class="ws" d="M21 14l9-6M21 19h13M21 24l9 6" opacity=".75"/>${d(33,6,.5)}${d(37,19,.5)}${d(33,32,.5)}<path d="M8 21v14"/>`,
    ryha: `<path class="s" d="M3 8l34 26"/><path class="ws" d="M8 13q4 7 1 13M17 20q4 6 0 12M26 27q2 4 0 8"/><circle cx="31" cy="11" r="5"/><path d="M34.5 14.5l3.5 3.5"/>`,
    vlhkomer: `${zem(16)}<g class="dot"><circle cx="8" cy="22" r="1.3"/><circle cx="30" cy="24" r="1.3"/><circle cx="11" cy="31" r="1.3"/><circle cx="28" cy="33" r="1.3"/></g><path d="M20 8v24"/><rect x="15" y="2" width="10" height="7" rx="1.5"/><path d="M18 5.5h4" opacity=".6"/>${d(20,25,.7)}`,
    drenaz: `${zem(12)}<path class="g" d="M8 12V6M8 9q-3 0-3-3M20 12V5M20 8q3 0 3-3M32 12V6"/><rect x="3" y="22" width="34" height="7" rx="3.5"/><g class="dot"><circle cx="10" cy="25.5" r="1"/><circle cx="17" cy="25.5" r="1"/></g><path class="ws" d="M25 18v15" stroke-width="3"/><path class="w" d="M27 23h9v5h-9z" stroke="none"/>`,
  };
  return k => `<svg viewBox="0 0 40 40" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${S[k]||S.zahon}</svg>`;
})();
// CO udelat (kratce, jako ukol) a obrazek; PROC je spocitane cislo nebo hlavni_cislo z katalogu
const AKCE = {
  S02:{t:'Odpoj okap od kanálu', i:'okap'},
  T07:{t:'Udělej jezírko nebo malou nádrž', i:'tun'},
  S01:{t:'Dej pod okap sud nebo nádrž', i:'sud'},
  Z01:{t:'Udělej dešťový záhon', i:'zahon'},
  Z10:{t:'Zakopej vsakovací box', i:'vsak'},
  Z04:{t:'Vyměň dlažbu za propustnou', i:'dlazba'},
  Z03:{t:'Vykopej průleh po vrstevnici', i:'pruleh'},
  Z02:{t:'Udělej zahradní tůň', i:'tun'},
  S03:{t:'Zelená střecha', i:'zstrecha'},
  S04:{t:'Světlá střecha', i:'svstrecha'},
  Z06:{t:'Zasaď strom', i:'strom'},
  Z05:{t:'Namulčuj záhony', i:'mulc'},
  Z07:{t:'Živý plot místo zdi', i:'plot'},
  Z08:{t:'Nech kus louky', i:'louka'},
  Z09:{t:'Pusť na zeď popínavky', i:'popinavky'},
  Z11:{t:'Zalévej dešťovkou a kapkově', i:'kapka'},
  Z12:{t:'Zakopej do záhonu ollu', i:'olla'},
  Z13:{t:'Suchomilný záhon místo trávníku', i:'step'},
  S05:{t:'Voda ze sprchy na zahradu', i:'sprcha'},
  S06:{t:'Splachuj dešťovkou', i:'wc'},
};
const AK = o => AKCE[o.id] || {t:o.nazev.split(' (')[0], i:'zahon'};
const KONEV_L = 10; // konev 10 l - prevod pro predstavu
const PRAC_SL = {1:'za víkend', 2:'pár dní, technika', 3:'projekt s firmou'};
function cenaKratce(o){ const c=(o.ceny||[]).find(c=>c.hodnota!=null||c.rozsah); if(!c) return ''; const v=c.rozsah?c.rozsah[0]:c.hodnota; if(!v) return 'skoro zadarmo'; return 'od '+fmt0(v)+' '+c.jednotka.replace('Kč/ks','Kč'); }
function procText(x, i, r, P){
  const o=x.o;
  if(x.enabler) return i.drain==='kanal' ? (kanP(i)<1 ? `Bez toho se sud a záhon plní jen z části střechy. Teď ti při ${P} mm odteče ze střechy ${fmt(r.roofOut*kanP(i))} m³ do kanálu.` : `Bez toho nefunguje sud ani záhon. Teď ti při ${P} mm odteče ze střechy ${fmt(r.roofOut)} m³ do kanálu.`) : 'Bez toho nefunguje sud ani záhon.';
  if(x.dV>=0.05){
    if(o.id==='S01'||o.id==='S06') return `Z deště ${P} mm zachytí ${fmt(x.dV)} m³${KONVE(x.dV)} na zálivku zadarmo.`;
    return `Z deště ${P} mm udrží doma ${fmt(x.dV)} m³${KONVE(x.dV,' (')}${x.dV<1?')':''}, voda zůstane v zahradě místo v kanálu.`;
  }
  const h=o.hlavni_cislo; if(h&&h.text) return h.text.charAt(0).toUpperCase()+h.text.slice(1)+'.';
  return o.popis||'';
}
// potrebna predchozi opatreni (rekurzivne): S06 -> S01 -> S02
function potreba(id, i, r, acc=new Set()){ const f=EFF[id]; if(!f) return acc; (f(i,r).needs||[]).forEach(n=>{ if(n==='S02'&&i.drain==='pozemek') return; if(!acc.has(n)){ acc.add(n); potreba(n,i,r,acc); } }); return acc; }
// skutecny dest: poslednich 30 dni z balicku pocasi (stejna data jako Jak bylo)
function posl30(i, ch){
  const P_=D.pocasi&&D.pocasi.dny; if(!P_) return null; const dny=Object.keys(P_).sort(); if(!dny.length) return null;
  const last=dny[dny.length-1], od=(()=>{const x=new Date(last+'T00:00:00Z'); x.setUTCDate(x.getUTCDate()-29); return x.toISOString().slice(0,10);})();
  let P=0, n=0, out=0, kept=0, roof=0, max=null;
  dny.filter(d=>d>=od).forEach(d=>{ const p=P_[d][0]; if(p==null) return; P+=p; if(p<1) return; n++; if(!max||p>max[1]) max=[d,p];
    const ii=Object.assign({}, i, {rain:p/1000, nkey:null}), rr=runoff(ii); out+=rr.out; roof+=rr.roofOut; if(ch) kept+=zadrzeni(ii, rr, ch).kept; });
  return {od, do:last, P, n, out, kept, roof, max};
}
const HOUBA = [[0,'Kapka','skoro všechno odteče'],[25,'Louže','něco zůstane'],[50,'Tůňka','většina zůstane'],[80,'Oáza','udržíš skoro všechno']];
function houbaLevel(pct){ let k=0; HOUBA.forEach((h,j)=>{ if(pct>=h[0]) k=j; }); return k; }
const ODZNAKY = [['prival','přívalu'],['sucho','suchu'],['horko','horku'],['zivot','pro život']];
function pzKrok4(i, r, ev, kept){
  const P=Math.round(i.rain*1000), $=id=>document.getElementById(id);
  const pct = r.out>0.01 ? Math.round(100*kept/r.out) : 100, lv=houbaLevel(pct), L=HOUBA[lv];
  // nejlepsi dalsi krok: nevybrane opatreni s nejvetsim prirustkem vody za praci
  let tip=null; if(lv<HOUBA.length-1 && r.out>0.01){ ev.fit.forEach(x=>{ if(chosen.has(x.o.id) || x.enabler) return; const s=new Set([...chosen, x.o.id, ...potreba(x.o.id,i,r)]); const g=zadrzeni(i,r,s).kept-kept; if(g>0.05 && (!tip || g/x.o.pracnost > tip.g/tip.x.o.pracnost)) tip={x,g}; }); }
  const ch = ev.fit.filter(x=>chosen.has(x.o.id)), ob=new Set(); ch.forEach(x=>oblastiOp(x.o).forEach(k=>ob.add(k))); if(kept>0.05) ob.add('prival');
  const p30 = posl30(i, chosen);
  $('pz-zahrada').innerHTML = BEZ_ZAHRADY(i) && PARC.vybrane.size ? `<div class="callout">Ve výběru je skoro jen dům, bez zahrady. <b>Patří k domu i zahrada? Označ ji v mapě</b> a nabídnu i záhon, strom nebo vsak. <button type="button" class="linkbtn" data-go="1">Označit zahradu</button></div>` : '';
  $('pz-houba').innerHTML = `<div class="h-top"><div><div class="eyebrow">Tvůj pozemek je</div><b class="lvl">${L[1]}</b> <span class="note">${L[2]}</span></div><div class="pct num">${pct}&nbsp;%</div></div>
    <div class="h-bar" role="img" aria-label="udržíš ${pct} % deště"><i style="width:${pct}%"></i>${HOUBA.slice(1).map(h=>`<span style="left:${h[0]}%"></span>`).join('')}</div>
    <div class="h-lv">${HOUBA.map((h,j)=>`<span class="${j<=lv?'on':''}" style="left:${h[0]}%">${h[1]}</span>`).join('')}</div>
    <p class="h-txt">Z deště ${P} mm udržíš doma <b>${fmt(kept)} m³</b> z ${fmt(r.out)} m³, které by jinak odtekly.${p30&&p30.n?` Za posledních 30 dní (${fmt0(p30.P)} mm) by zůstalo <b>${fmt(p30.kept)} m³</b> z ${fmt(p30.out)} m³.`:''}</p>
    ${tip?`<p class="h-next">Do další úrovně: zkus <button type="button" class="linkbtn" data-pick="${tip.x.o.id}">${AK(tip.x.o).t.toLowerCase()}</button> (+${fmt(tip.g)} m³).</p>`:''}
    <div class="h-odz"><span class="note">Pomáháš proti:</span>${ODZNAKY.map(([k,n])=>`<span class="${ob.has(k)?'on':''}">${ob.has(k)?'✓ ':''}${n}</span>`).join('')}</div>
    <p class="h-toast note" id="pz-toast" aria-live="polite">${PZ.toast||''}</p>`;
  $('pz-mini-h').innerHTML = `<b>${L[1]}</b><span class="mb"><i style="width:${pct}%"></i></span><span class="num">${pct}&nbsp;%</span>`;
}
function tileHTML(x, i, r, P){
  const o=x.o, a=AK(o), on=chosen.has(o.id), needs=[...potreba(o.id,i,r)].filter(n=>!chosen.has(n));
  const cena=cenaKratce(o), voda = x.enabler ? 'nutné pro další' : (x.dV>=0.05 ? `+${fmt(x.dV)} m³` : '');
  return `<div class="tile ${on?'on':''}">
    <button type="button" class="tile-h" data-pick="${o.id}" aria-pressed="${on}">
      <span class="ico">${IK(a.i)}</span>
      <span class="tx"><b>${a.t}</b><span class="proc">${procText(x,i,r,P)}</span>
        <span class="tags"><span>${PRAC_IK[o.pracnost]||''} ${PRAC_SL[o.pracnost]||''}</span>${cena?`<span>${cena}</span>`:''}${voda?`<span class="w">${voda}</span>`:''}</span></span>
      <span class="tick" aria-hidden="true"></span>
    </button>
    ${on&&needs.length?`<div class="note tile-n">Aby to fungovalo, vyber i: ${needs.map(n=>byId[n]?AK(byId[n]).t.toLowerCase():n).join(', ')}.</div>`:''}
    <details data-k="${o.id}"><summary>Proč a jak</summary>
      <div class="eff"><b>${o.nazev}.</b> ${o.popis||''}</div>
      <div class="one">${x.text}</div>
      ${oblastiOp(o).has('zivot')&&o.ucinky.primarni.includes('B')?'<div class="zivot">+ život v zahradě</div>':''}
      ${kdeText(o)}
      <details><summary><b>Pro zvídavé</b> - zdroje, cena, povolení, financování</summary><ul>
        <li>Cena: ${cenaText(o)}</li><li>Financování: ${finText(o)}</li>
        <li>Povolení: ${povText(o)}</li>
        ${o.kvantifikace.map(k=>`<li>${CZ.ucinek[k.ucinek]||k.ucinek}: ${k.popis} ${ZN[k.znacka]||''}${(k.zdroj||[]).map(z=>D.zdroje[z]?` <a class="src" href="${D.zdroje[z].url||'#'}" target="_blank" rel="noopener">${D.zdroje[z].nazev.split(':')[0].slice(0,60)}</a>`:'').join(';')}</li>`).join('')}
        ${o.nedohledano&&o.nedohledano.length?`<li>Nedohledáno: ${o.nedohledano.join('; ')}</li>`:''}
        ${o.pozn_poctivost?`<li>${o.pozn_poctivost}</li>`:''}
      </ul></details>
    </details></div>`;
}
function pzPick(id){
  const i=inputs(), r=runoff(i); PZ.toast='';
  if(chosen.has(id)) chosen.delete(id);
  else { chosen.add(id); const add=[...potreba(id,i,r)].filter(n=>!chosen.has(n)); add.forEach(n=>chosen.add(n));
    if(add.length) PZ.toast=`Přidal jsem i: ${add.map(n=>byId[n]?AK(byId[n]).t.toLowerCase():n).join(', ')} - bez toho by to nefungovalo.`; }
  recalc(); pzStav();
}
document.getElementById('tab-pozemek').addEventListener('click', e=>{ const b=e.target.closest('[data-pick]'); if(!b) return; e.preventDefault(); pzPick(b.dataset.pick); });

function recalc(){
  const i=inputs(), r=runoff(i);
  const rainmm=Math.round(i.rain*1000);
  // krok 3
  $('flow').innerHTML = `<tr><th>plocha</th><th class="num">m²</th><th class="num">C</th><th class="num">odteče m³</th></tr>
    <tr><td>střecha <span class="note">(první 1 mm zůstane na střeše)</span></td><td class="num">${fmt0(i.roof)}</td><td class="num">${r.cR}</td><td class="num">${fmt(r.roofOut)}</td></tr>
    <tr><td>zpevněné plochy</td><td class="num">${fmt0(i.paved)}</td><td class="num">${r.cP}</td><td class="num">${fmt(r.pavedOut)}</td></tr>
    <tr><td>zelené plochy <span class="note">(CN ${fmt0(r.g.cn2s)}${r.g.w3?` / nasycená ${fmt0(r.g.cn3s)}, váha ${fmt0(100*r.g.w3)} %`:''}; déšť do ${fmt0(r.g.Ia_mm)} mm se vsákne celý)</span></td><td class="num">${fmt0(i.green)}</td><td class="num">${fmt(r.cG,2)}</td><td class="num">${fmt(r.greenOut)}</td></tr>
    <tr class="total"><td>celkem pryč z pozemku při ${rainmm} mm</td><td class="num">${fmt0(i.roof+i.paved+i.green)}</td><td></td><td class="num">${fmt(r.out)} m³</td></tr>`;
  // účinky zvolených
  renderPritok(i);
  const z = zadrzeni(i, r, chosen); const ev = z.ev; let kept = z.kept, keptYear = z.keptYear;
  const pct=(x)=> r.out>0? 100*x/r.out:0;
  $('pz-pp-h').textContent = `Kolik vody odteče při dešti ${rainmm} mm`;
  $('bars').innerHTML = `<div class="bar"><span>teď</span><div class="track"><i class="away" style="width:100%"></i></div><span class="num">${fmt(r.out)} m³</span></div>
    <div class="bar"><span>s tvými opatřeními</span><div class="track"><i class="kept" style="width:${pct(kept)}%"></i><i class="away" style="width:${100-pct(kept)}%"></i></div><span class="num">${fmt(r.out-kept)} m³</span></div>`;
  $('year').textContent = `Za rok (${fmt0(K.srazky_rocni_mm.hodnota)} mm, stanice ČHMÚ Koryčany 1991-2020 ✅) odteče ze střechy a zpevněných ploch zhruba ${fmt0(r.yearRoof+r.yearPaved)} m³ (po odečtení 1 mm z každého deště: ${fmt0(RAIN_Y_NEPR*1000)} mm z ${fmt0(K.srazky_rocni_mm.hodnota)})${r.yearGreen!=null?`, ze zelených ploch ${fmt0(r.yearGreen)} m³ (SCS-CN po dnech z řady denních úhrnů ČHMÚ)`:'; ze zelených ploch zatím nepočítáno (čeká na rozdělení denních úhrnů ze stanice ČHMÚ - vyrob_srazky.bat)'}. Se zvolenými opatřeními zůstane u tebe až ${fmt0(keptYear)} m³.`;
  // karty
  if(!$('pz-co').children.length) coButtons('pz-co', PZCO, recalc);
  const P=Math.round(i.rain*1000);
  const fitCo=ev.fit.filter(x=>coMatch(x.o,PZCO));
  const voda=fitCo.filter(x=>x.enabler||x.dV>=0.05||(x.dYear||0)>=1), jine=fitCo.filter(x=>!voda.includes(x));
  // otevrene "Proc a jak" zustanou otevrene i po prepocitani (driv se po vyberu vse sbalilo)
  const otevrene=new Set([...document.querySelectorAll('#cards details[open][data-k], #unfit details[open][data-k]')].map(d=>d.dataset.k));
  $('cards').innerHTML = (voda.length?`<h3 class="t-h">Zadrží vodu z deště <span class="note">(${voda.length})</span></h3><div class="tiles">${voda.map(x=>tileHTML(x,i,r,P)).join('')}</div>`:'')
    + (jine.length?`<h3 class="t-h">Proti suchu, horku a pro život <span class="note">(${jine.length})</span></h3><div class="tiles">${jine.map(x=>tileHTML(x,i,r,P)).join('')}</div>`:'')
    + (!fitCo.length?'<p class="note">Pro zvolené oblasti tu nic není, zruš filtr nahoře.</p>':'');
  $('unfit').innerHTML = ev.unfit.length? `<details data-k="unfit"><summary><b>Nehodí se k tvému pozemku (${ev.unfit.length})</b> <span class="note">- proč</span></summary><ul>${ev.unfit.map(x=>`<li><b>${AK(x.o).t}</b> - ${x.fit}</li>`).join('')}</ul></details>` : '';
  document.querySelectorAll('#cards details[data-k], #unfit details[data-k]').forEach(d=>{ if(otevrene.has(d.dataset.k)) d.open=true; });
  pzKrok4(i, r, ev, kept);
  // krok 5
  const n=200;
  pzRender(i, r, kept, keptYear, n);
  const dest_adj={'10':'běžném dešti','20':'silném dešti','32.2':'lijáku'}[$('in-rain').value]||'dešti';
  $('scale').innerHTML = `Při ${n} domácnostech srovnatelné velikosti zůstane při jednom ${dest_adj} (${rainmm} mm) zhruba <b>${fmt0(kept*n)} m³</b> vody v půdě a zahradách místo v kanálu. To je rozdíl mezi „odteklo“ a „zůstalo“, který může měnit poušť v oázu.`;
  renderUzemi();
}
['in-roof','in-paved','in-pavedtype','in-green','in-greentype','in-drain','in-slope','in-soil','in-rain'].forEach(id=>$(id).addEventListener('input',recalc));

// ---------- území (25. 10. 2026: kapitoly ve stylu Jak bylo, opatření jménem místo kódu, jeden výběr deště)
// [kód, štítek tlačítka, ikona, tvar do věty "každá měla ..."]
const UZ_PACK=[['S02','odpojit okap od kanálu','okap','odpojený okap'],['Z01','dešťový záhon','zahon','dešťový záhon'],['S01','sud nebo nádrž 1 m³','sud','sud nebo nádrž'],['Z04','propustná dlažba místo betonu','dlazba','propustnou dlažbu']];
const UZ_DEST=[['10','běžný','10 mm'],['20','silný','20 mm'],['32.2','liják','32 mm'],['53.2','vzácný liják','53 mm'],['87','extrémní','87 mm']];
const destKdy = v => ({'10':'asi '+fmt0(cetnost(10)||17)+'x za rok','20':'asi '+fmt0(cetnost(20)||5)+'x za rok','32.2':'jednou za 2 roky','53.2':'jednou za 10 let','87':'jednou za 100 let','26.2':'krátká bouřka, jednou za 5 let','93.5':'jako 12. 6. 2012'})[v]||'';
const aJ = a => a.length<2 ? (a[0]||'') : a.slice(0,-1).join(', ')+' a '+a[a.length-1];
const UZ_POVODI = {'mimo dílčí povodí':'ostatní části území','Koryčany (Kyjovka, ř. km 75,69)':'Koryčany - povodí Kyjovky','Koryčany (Stříbrník, ř. km 1,07)':'Koryčany - povodí Stříbrníku'};
const kcU=(n,c,t)=>`<div class="jb-k"><div class="num" style="color:var(${c})">${n}</div><div>${t}</div></div>`;
function renderUzemi(){
  const n=+$('u-n').value||0, roof=+$('u-roof').value||0, paved=+$('u-paved').value||0, rain=+$('u-rain').value/1000, pct=+$('u-pct').value/100, P=Math.round(rain*1000);
  $('u-pct-val').textContent=Math.round(pct*100);
  const pack=[...document.querySelectorAll('#u-pack button[aria-pressed="true"]')].map(b=>b.dataset.m);
  const moje = UZ.moje && pzReady();
  document.getElementById('tab-uzemi').classList.toggle('u-moje', moje);
  $('u-zaklad').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed', String((b.dataset.z==='moje')===moje)));
  $('u-zaklad').querySelector('[data-z="moje"]').disabled = !pzReady();
  const i = moje ? Object.assign(inputs(), {rain, nkey: $('u-rain').selectedOptions[0]?.dataset.n||null}) : {roof,paved,pavedType:'dlazba_piskove_spary',green:250,drain:'kanal',slope:3,soil:'B',rain};
  const r=runoff(i); let per=0, perY=0;
  if(moje){ const z=zadrzeni(i, r, chosen); per=z.kept; perY=z.keptYear;
    const nazvy=[...chosen].filter(id=>byId[id] && z.ev.fit.some(x=>x.o.id===id)).map(id=>AK(byId[id]).t.toLowerCase());
    $('u-moje-n').hidden=false;
    $('u-moje-n').innerHTML=`<b>Počítám, jako by každá zapojená domácnost měla pozemek jako ty:</b> střecha ${fmt0(i.roof)} m², dlažba ${fmt0(i.paved)} m², zahrada ${fmt0(i.green)} m², svody ${svodyTxt(i)}; opatření: ${nazvy.length?nazvy.join(', '):'zatím žádné, které zadrží vodu'}. Jedna domácnost tak udrží ${fmt(per)} m³ z deště ${P} mm. <button type="button" class="linkbtn" data-tab-go2="pozemek">Změnit u svého domu</button><br><span class="note">Domy v obci mají různé střechy a půdy, je to „co kdyby“, ne odhad pro obec 🤔. Průměrný dům v území má půdorys __ROOF__ m² (ČÚZK ✅).</span>`;
  } else $('u-moje-n').hidden=true;
  const bezOkapu = !moje && !pack.includes('S02') && (pack.includes('Z01')||pack.includes('S01'));
  $('u-pozor').hidden = !bezOkapu;
  if(bezOkapu) $('u-pozor').innerHTML='<b>Dešťový záhon a sud bez odpojeného okapu nic nezadrží</b>, voda z okapu teče do kanálu a k nim se nedostane. Zapni i „odpojit okap od kanálu“.';
  if(!moje && pack.includes('S02')){ if(pack.includes('Z01')){const e=EFF.Z01(i,r); per+=e.dV; perY+=e.dYear;} if(pack.includes('S01')){const e=EFF.S01(i,r); per+=e.dV; perY+=e.dYear;} }
  if(!moje){ if(pack.includes('Z04')){const e=EFF.Z04(i,r); per+=e.dV; perY+=e.dYear;}
  per=Math.min(per,r.roofOut+r.pavedOut); perY=Math.min(perY,r.yearRoof+r.yearPaved); }
  const hh=Math.round(n*pct), tot=per*hh, totY=perY*hh;
  const allOut=(moje ? r.out : r.roofOut+r.pavedOut)*n;
  const formy = moje ? null : pack.map(id=>UZ_PACK.find(x=>x[0]===id)[3]);
  $('u-veta').innerHTML = !hh ? `Posuň níž, kolik domácností se zapojí, a vyber, co udělají.`
    : (moje||formy.length) ? `Kdyby se zapojilo ${Math.round(pct*100)} % domácností (${fmt0(hh)} z ${fmt0(n)}) a každá ${moje?'udělala totéž co ty':'měla '+aJ(formy)}, zůstane při dešti ${P} mm (${destKdy($('u-rain').value)}) v půdě a zahradách <b>${fmt0(tot)} m³</b> vody místo v kanálu.`
    : `Vyber níž, co zapojené domácnosti udělají.`;
  $('u-sum').innerHTML = kcU(fmt0(hh),'--accent',`domácností z ${fmt0(n)} se zapojí`)
    + kcU(`${fmt0(tot)} m³`,'--water',`zůstane z jednoho deště ${P} mm. Teď ${moje?'z pozemků':'ze střech a dvorů'} všech domácností odteče ${fmt0(allOut)} m³.`)
    + kcU(`${fmt0(totY)} m³`,'--ok',`za rok, to je asi ${fmt0(totY/10)} cisteren po 10 m³`);
  const U=D.uzemi, spadne=U.plocha_ha*1e4*rain;
  $('u-limit').innerHTML=`${fmt0(tot)} m³ je ${fmt(100*tot/Math.max(1,spadne),2)} % vody, která při ${P} mm spadne na celé území (${fmt0(spadne)} m³). Povodňovou vlnu na Kyjovce to nezmění. Na tu jsou potřeba změny na polích a v lesích (kapitola 3) a na potocích (kapitola 4).`;
  $('u-plus').innerHTML=`${fmt0(totY)} m³ vody za rok zůstane v půdě a zahradách místo v kanálu, bez jediné velké stavby. A při každém takovém dešti steče do potoka o ${fmt0(tot)} m³ méně a pomaleji.`;
  // rozpad podle dilcich povodi (podil podle poctu budov, CUZK INSPIRE BU)
  const celk=Object.values(U.podle_povodi).reduce((t,x)=>t+x.pocet,0);
  const sidla=Object.entries(U.podle_povodi).map(([k,x])=>[UZ_POVODI[k]||k, x.pocet/celk]);
  const od=U.odtok['P'+P+'mm'];
  $('u-table').innerHTML=`<tr><th>část území (podíl podle počtu budov)</th><th class="num">domácností</th><th class="num">zapojí se</th><th class="num">m³ na déšť</th><th class="num">m³ za rok</th></tr>`+
    sidla.map(([s,p])=>`<tr><td>${s}</td><td class="num">${fmt0(n*p)}</td><td class="num">${fmt0(n*p*pct)}</td><td class="num">${fmt0(tot*p)}</td><td class="num">${fmt0(totY*p)}</td></tr>`).join('')+
    `<tr class="total"><td>celé území (Kyjovka pod Koryčany)</td><td class="num">${fmt0(n)}</td><td class="num">${fmt0(hh)}</td><td class="num">${fmt0(tot)}</td><td class="num">${fmt0(totY)}</td></tr>`;
  $('u-zdroj').innerHTML=`V území modelu (${fmt0(U.plocha_ha)} ha, povodí Kyjovky k jezu před Mouchnicemi bez povodí nad přehradou) je ${fmt0(U.budov)} budov s půdorysem ${fmt0(U.strechy_m2/1e4*10)/10} ha, z toho ${fmt0(U.rd_pocet)} rodinných domů (${fmt0(U.rd_strechy_m2/1e4*10)/10} ha), ČÚZK INSPIRE BU ✅, 19. 10. 2026. Zpevněné plochy u domů v datech nejsou, je to odhad. Počítá se jen voda ze střech a dvorů rodinných domů; velké střechy jsou v kapitole 2.${od?` Povrchový odtok z celého území při ${P} mm je ${fmt0(od.objem_m3)} m³ (SCS-CN, průměrné číslo odtoku ${U.cn_vazene}, běžně vlhká půda); domácnosti z něj udrží ${fmt(100*tot/od.objem_m3,1)} %.`:''} Dešťový záhon, sud a propustná dlažba se počítají stejně jako u výpočtu pro jeden dům (průměrný dům: zahrada 250 m², půda B, sklon 3 %).`;
  // kapitola 5: velke projekty (bez kodu, kod jen v katalogu)
  $('u-context').innerHTML = D.opatreni.filter(o=>o.kontext).map(o=>{ const h=o.hlavni_cislo, c=cenaText(o);
    return `<div class="card"><b class="uz-ctx-t">${o.nazev}</b>${o.popis?`<p class="uz-ctx-p">${o.popis}</p>`:''}${h&&h.text?`<p class="uz-ctx-h"><b>Co to udělá:</b> ${h.text}</p>`:''}
    <div class="meta"><span class="chip">rozhoduje: ${o.rozhoduje.map(r=>CZ.rozhoduje[r].split(' ')[0]).join(', ')}</span><span class="chip">povolení: ${CZ.povoleni[String(o.povoleni)]}</span>${c!=='cena neověřena'?`<span class="chip">${c}</span>`:''}</div>
    <details class="kde"><summary>Co o tom víme a z čeho to zaplatit</summary><ul>${o.kvantifikace.map(k=>`<li>${k.popis} ${ZN[k.znacka]||''}</li>`).join('')}${o.pozn_poctivost?`<li>${o.pozn_poctivost}</li>`:''}</ul><div class="note">Financování: ${finText(o)}</div></details>${kdeText(o)}</div>`; }).join('');
}
const UZ = {moje:false};
document.getElementById('u-zaklad').addEventListener('click', e=>{ const b=e.target.closest('button[data-z]'); if(!b || b.disabled) return; UZ.moje = b.dataset.z==='moje'; renderUzemi(); });
document.getElementById('tab-uzemi').addEventListener('click', e=>{ const b=e.target.closest('[data-tab-go2]'); if(!b) return; document.querySelector('nav.tabs button[data-tab="pozemek"]').click(); window.scrollTo({top:0}); });
// ---------- velke strechy podle ucelu: kdo rozhoduje a co muze udelat (slovy, ne kody katalogu)
const UCEL_KDO = {
  'domácnosti':['domácnosti','odpojit okap od kanálu, sud nebo nádrž, dešťový záhon nebo vsakovací objekt (NZÚ, vlastní)'],
  'průmysl':['firmy (areály)','odpojit svody, vsak nebo nádrž na areálu, zelená střecha (OPŽP 1.3.4), propustné plochy'],
  'zemědělství':['zemědělské podniky','odpojit svody, nádrž na závlahu, vsak, propustné plochy dvorů'],
  'vedlejší stavba (garáž, kůlna)':['domácnosti','sud nebo IBC nádrž u kůlny'],
  'veřejná služba':['obec, škola, kraj','zadržet a vsakovat vodu z veřejných budov (OPŽP 1.3.4), propustné chodníky a parkoviště, zelená střecha'],
  'bytový dům':['SVJ, družstva, obec','odpojit svody, vsak nebo nádrž, zelená střecha (NZÚ bytové domy 💻 ověřit)'],
  'obchody a služby':['firmy','odpojit svody, propustné parkoviště a plochy'], 'neuvedeno':['?','']};
// slouceni ucelu RUIAN do skupin (rozhodnuti uzivatele 21. 10. 2026)
const UCEL_SKUPINA = {'rodinný dům':'domácnosti', 'bydlení':'domácnosti', 'kancelář':'obchody a služby', 'obchod':'obchody a služby', 'obchod a služby':'obchody a služby'};
// karty "kdo s tim muze co udelat": skupiny podle toho, kdo rozhoduje
const UZ_KDO = [
  ['Domácnosti', ['domácnosti','vedlejší stavba (garáž, kůlna)'], ['odpojit okap od kanálu','sud nebo nádrž, i u garáže a kůlny','dešťový záhon nebo vsakovací objekt'], 'pozemek'],
  ['Firmy a průmysl', ['průmysl','obchody a služby'], ['odpojit svody a vodu vsakovat nebo jímat na areálu','zelená střecha','propustné parkoviště a plochy']],
  ['Obec, škola, kraj', ['veřejná služba'], ['zadržet vodu z veřejných budov','propustné chodníky a parkoviště','zelená střecha na škole nebo úřadě']],
  ['Zemědělské podniky', ['zemědělství'], ['nádrž na vodu ze střech pro závlahu','vsak a propustné dvory']],
  ['Bytové domy (SVJ, družstva)', ['bytový dům'], ['odpojit svody, vsak nebo nádrž','zelená střecha']]];
function renderStrechy(){
  const rain=+$('u-rain').value/1000, P=Math.round(rain*1000); const U={};
  for(const [u,x] of Object.entries(D.uzemi.podle_ucelu)){ const g=UCEL_SKUPINA[u]||u; U[g]=U[g]||{pocet:0,plocha_strech_m2:0}; U[g].pocet+=x.pocet; U[g].plocha_strech_m2+=x.plocha_strech_m2; }
  const rows=Object.entries(U).map(([u,x])=>({u,n:x.pocet,a:x.plocha_strech_m2,v:x.plocha_strech_m2*rain})).sort((a,b)=>b.a-a.a);
  const tot=rows.reduce((t,r)=>t+r.v,0), totA=rows.reduce((t,r)=>t+r.a,0), mx=Math.max(...rows.map(r=>r.v));
  const bud=(k)=>k===1?'budova':k<5?'budovy':'budov';
  $('s-bars-h').textContent=`Voda ze střech při jednom dešti ${P} mm`;
  $('s-bars').innerHTML=rows.filter(r=>r.u!=='neuvedeno').map(r=>`<div class="uz-bar"><span>${r.u} <small>${fmt0(r.n)} ${bud(r.n)}</small></span><span class="b"><i style="width:${(100*r.v/mx).toFixed(1)}%"></i></span><span class="num">${fmt0(r.v)} m³</span></div>`).join('')
    +`<div class="uz-bar uz-bar-t"><span><b>všechny budovy</b> <small>${fmt0(rows.reduce((t,r)=>t+r.n,0))}</small></span><span></span><span class="num"><b>${fmt0(tot)} m³</b></span></div>`;
  $('s-kdo').innerHTML=UZ_KDO.map(([t,sk,co,go])=>{ const v=sk.reduce((s,k)=>s+(U[k]?U[k].plocha_strech_m2*rain:0),0), nb=sk.reduce((s,k)=>s+(U[k]?U[k].pocet:0),0);
    const vb = (sk[0]==='domácnosti' && U[sk[1]]) ? `${fmt0(U[sk[0]].pocet)} domů a ${fmt0(U[sk[1]].pocet)} garáží a kůlen` : `${fmt0(nb)} ${bud(nb)}`;
    return `<div><b>${t}</b><span class="v">${vb}, ${fmt0(v)} m³ při ${P} mm</span><ul>${co.map(c=>`<li>${c}</li>`).join('')}</ul>${go?`<a href="#" data-tab-go3="${go}" class="uz-go">Spočítej svůj pozemek →</a>`:''}</div>`; }).join('');
  $('s-table').innerHTML=`<tr><th>účel budov</th><th class="num">budov</th><th class="num">střechy ha</th><th class="num">m³ na déšť ${P} mm</th><th class="num">m³ na budovu</th><th>kdo rozhoduje</th><th>co může udělat</th></tr>`+
    rows.map(r=>`<tr><td>${r.u}</td><td class="num">${fmt0(r.n)}</td><td class="num">${fmt(r.a/1e4)}</td><td class="num">${fmt0(r.v)}</td><td class="num">${fmt(r.v/r.n)}</td><td>${(UCEL_KDO[r.u]||['',''])[0]}</td><td>${(UCEL_KDO[r.u]||['',''])[1]}</td></tr>`).join('')+
    `<tr class="total"><td>všechny budovy v území</td><td class="num">${fmt0(rows.reduce((t,r)=>t+r.n,0))}</td><td class="num">${fmt(totA/1e4)}</td><td class="num">${fmt0(tot)}</td><td></td><td></td><td></td></tr>`;
  const rd=U['domácnosti'], pr=U['průmysl'];
  $('s-veta').innerHTML=`Jedna průměrná průmyslová střecha dá při dešti tolik vody jako <b>${fmt0(pr.plocha_strech_m2/pr.pocet/(rd.plocha_strech_m2/rd.pocet))} rodinných domů</b>. O takové střeše rozhoduje jeden majitel nebo jedna rada, ne stovky lidí.`;
  $('s-veta-z').innerHTML=`${fmt0(pr.pocet)} průmyslových budov má dohromady ${fmt(pr.plocha_strech_m2/1e4)} ha střech, to je ${fmt0(100*pr.plocha_strech_m2/rd.plocha_strech_m2)} % plochy střech všech ${fmt0(rd.pocet)} rodinných domů.`;
  $('s-limit').innerHTML=`<b>Co v datech chybí:</b> kam tyhle střechy dnes odvádějí vodu (kanalizace, vsak, potok). Zjistit se to dá u provozovatelů. Otázka pro město: je kanalizace jednotná, nebo oddílná?`;
}
renderStrechy(); $('u-rain').addEventListener('input',renderStrechy);
// ---------- hraz na potoce (jadro.js nadrz v0.3; toky.json a smer_v se dotahuji az tady)
// ---------- mapa eroze orne pudy (USLE po bunkach: R prumer orne x K x LS x C; P = 1, u vrstevnic se v mape nepocita)
// scenar 0: C 0,2 (obilniny); 1: C 0,1 (bez orby, meziplodiny); 2: jako 1 + udolnice >= 1 ha a svahy >= 7 st. zatravnene C 0,01 (P05, P06)
let erMap=null, erVrstva=null, erSc=0;
const ER_TRIDY = [[2,'#7fb685','do 2 t/ha'],[9,'#e8c34a','2-9 t/ha'],[20,'#d9822b','9-20 t/ha'],[Infinity,'#a23b3b','nad 20 t/ha']];
const hexRGB = h=>[1,3,5].map(k=>parseInt(h.slice(k,k+2),16));
function erC(i, sc){
  if(sc===0) return 0.2;
  if(sc===2){ const a=Jadro.akumulace(i), sk=Jadro.sklonDeg(i); if((a!=null && a*Jadro.plochaB>=1e4) || (sk!=null && sk>=7)) return 0.01; }
  return 0.1;
}
function erA(i, sc){ return K.usle.R_korycany.orna_prumer * Jadro.p.usle_ls[i]/10 * Jadro.p.usle_k[i]/100 * erC(i, sc); }
function erozeKresli(){
  if(!erMap || !KRAJ.orna || !KRAJ.orna.length) return;
  const G=K.usle.Gp_t_ha_rok['od_2026-07-01'];
  if(erVrstva){ erVrstva.remove(); erVrstva=null; }
  const RGB=ER_TRIDY.map(t=>hexRGB(t[1]));
  const im=Jadro.obrazek(i=>{ if(!KRAJ.ornaM[i]) return null; const A=erA(i,erSc); const k=ER_TRIDY.findIndex(t=>A<t[0]); return [...RGB[k],200]; }, KRAJ.ornaBB, matchMedia('(max-width:600px)').matches?700:1000);
  const c=document.createElement('canvas'); c.width=im.width; c.height=im.height; c.getContext('2d').putImageData(new ImageData(im.data,im.width,im.height),0,0);
  erVrstva=L.imageOverlay(c.toDataURL(),im.bounds,{opacity:.85}).addTo(erMap);
  let n=0, nad=0, sum=0; for(const i of KRAJ.orna){ const A=erA(i,erSc); n++; sum+=A; if(A>G.ostatni) nad++; }
  const ha=n*Jadro.plochaB/1e4;
  $('er-sum').innerHTML = `Z orné půdy (${fmt0(ha)} ha) se smývá průměrně <b>${fmt(sum/n,1)} t/ha za rok</b>. Na ${fmt0(100*nad/n)} % plochy je to víc, než kolik je přípustné (${G.ostatni} t/ha).`;
  $('er-sum-z').innerHTML = `<b>Mapa eroze:</b> přípustná ztráta ${G.ostatni} t/ha za rok ✅; na mělkých půdách je přípustné jen ${G.melke} t/ha, ty mapa nerozlišuje. Model USLE pro osvětu: délka svahu z výškopisu neví o mezích a cestách, proto na dlouhých svazích spíš přehání; závazná je kalkulačka VÚMOP.`;
}
function erozeInit(){
  if(erMap){ erMap.invalidateSize(); return; }
  erMap = L.map('er-map',{zoomControl:true, scrollWheelZoom:false}).setView([49.105,17.165],13);
  L.tileLayer('https://ags.cuzk.gov.cz/arcgis1/rest/services/ZTM_WM/MapServer/WMTS/tile/1.0.0/ZTM_WM/default/GoogleMapsCompatible/{z}/{y}/{x}',{maxZoom:19,attribution:'ČÚZK - on-line (ZTM); eroze: USLE, R VÚMOP/ČHMÚ, K z BPEJ (SPÚ)'}).addTo(erMap);
  $('er-leg').innerHTML = ER_TRIDY.map(t=>`<span><i style="background:${t[1]}"></i>${t[2]}</span>`).join('');
  $('er-sum').textContent='Načítám terén a půdy...';
  const cekej = ()=> (jadroStav==='ok' && KRAJ.orna) ? Promise.resolve() : (jadroStav==='chyba' ? Promise.reject('rastry') : new Promise(r=>setTimeout(r,300)).then(cekej));
  cekej().then(()=>{ const b=KRAJ.ornaBB; erMap.fitBounds([[b[1],b[0]],[b[3],b[2]]]);
    L.layerGroup(KRAJ.geom.map(poly=>L.polyline(poly[0].map(([x,y])=>[y,x]),{color:'#1f6f8b',weight:1.5,opacity:.7,dashArray:'4 4',interactive:false}))).addTo(erMap); erozeKresli(); })
    .catch(()=>{ $('er-sum').textContent='Rastry se nenačetly - mapa eroze nefunguje.'; });
}
document.getElementById('er-sc').addEventListener('click',e=>{ const b=e.target.closest('button[data-sc]'); if(!b) return;
  erSc=+b.dataset.sc; document.querySelectorAll('#er-sc button').forEach(x=>x.setAttribute('aria-pressed', x===b)); erozeKresli(); });
let damMap=null, damVrstva=null, damStav='nic';
function hrazInit(){
  if(damMap){ damMap.invalidateSize(); return; }
  damMap = L.map('dam-map',{zoomControl:true}).setView([49.108,17.17],14);
  L.tileLayer('https://ags.cuzk.gov.cz/arcgis1/rest/services/ZTM_WM/MapServer/WMTS/tile/1.0.0/ZTM_WM/default/GoogleMapsCompatible/{z}/{y}/{x}',{maxZoom:19,attribution:'ČÚZK - on-line (ZTM)'}).addTo(damMap);
  damStav='nacitam'; $('h-out').innerHTML='<p class="note">Načítám toky a terén...</p>';
  const cekej = ()=> jadroStav==='ok' ? Promise.resolve() : (jadroStav==='chyba' ? Promise.reject('rastry') : new Promise(r=>setTimeout(r,300)).then(cekej));
  cekej().then(()=>Jadro.nactiProNadrze(BASE+'data/web/')).then(()=>{
    damStav='ok';
    L.layerGroup(Jadro.toky.linie.map(l=>L.polyline(l.x.map((X,k)=>{const q=Jadro.xyNaLonLat(X,l.y[k]); return [q[1],q[0]];}),{color:'#1a7fd6',weight:3,opacity:.85}))).addTo(damMap);
    $('h-out').innerHTML='<p class="note">Klikni na modrý potok.</p>';
  }).catch(err=>{ damStav='chyba'; console.warn('nadrze',err); $('h-out').innerHTML='<p class="note">Toky nebo terén se nenačetly - tato část nefunguje.</p>'; });
  damMap.on('click',e=>{ hrazPosledni=[e.latlng.lng,e.latlng.lat]; hrazSpocti(); });
}
let hrazPosledni=null;
function hrazSpocti(){
  const h=+$('h-vyska').value;
  const vd=$('h-vd');
  $('h-tech').textContent='';
  if(!hrazPosledni || damStav!=='ok'){ vd.style.display='none'; return; }
  if(damVrstva){ damVrstva.remove(); damVrstva=null; }
  const n=Jadro.nadrz(hrazPosledni[0],hrazPosledni[1],h,{polomerM:60});
  vd.style.display = n && n.info && n.info.length ? '' : 'none';
  if(n && n.info) vd.innerHTML = '<b>Pro informaci:</b> ' + n.info.join(' ');
  if(!n){ $('h-out').innerHTML='<p class="note">Mimo data modelu.</p>'; return; }
  if(n.chyba==='daleko_od_toku'){ $('h-out').innerHTML=`<p class="note">Hráz se staví jen na potoce (modré čáry). Nejbližší je ${fmt0(n.vzdalenost_m)} m od kliku - klikni blíž.</p>`; return; }
  damVrstva=L.layerGroup().addTo(damMap);
  if(n.maska){ const bb=Jadro.obalMasky(n.maska,30); if(bb){ const im=Jadro.obrazek(i=>n.maska[i]?[30,110,220,170]:null,bb,900); const c=document.createElement('canvas'); c.width=im.width; c.height=im.height; c.getContext('2d').putImageData(new ImageData(im.data,im.width,im.height),0,0); L.imageOverlay(c.toDataURL(),im.bounds,{opacity:.75,interactive:false}).addTo(damVrstva);} }
  if(n.obrys_lonlat) L.polygon(n.obrys_lonlat.map(([lo,la])=>[la,lo]),{color:'#1e6ec8',weight:1,dashArray:'4 3',fillOpacity:.35}).addTo(damVrstva);
  L.polyline(n.hraz_lonlat.map(([lo,la])=>[la,lo]),{color:'#a23b3b',weight:5}).addTo(damVrstva);
  const P=+$('h-rain').value, W3=vahaCN3Sel($('h-rain'));
  const st=Jadro.statBunek(n.povodi_bunky,P,2).odtok;
  const odt = st ? st.objem_m3*(1-W3)+st.objem_m3_cn3*W3 : 0;
  const tun=n.typ==='tun_udolnice', V=n.objem_m3, rz=a=>`${fmt0(a[0])} - ${fmt0(a[1])}`;
  const pod=Math.min(100,100*V/Math.max(1,odt));
  $('h-out').innerHTML = `<div class="sum">`+
    `<div><div class="eyebrow">${tun?'tůň / poldr v údolnici (orientačně)':'nádrž za hrází'}</div><div class="num" style="font-size:1.4rem">${tun?rz(n.objem_rozsah_m3):fmt0(V)} m³</div><div class="note">${tun?'rozsah: údolí tvaru V až ploché dno':'zatopí '+fmt0(n.plocha_ha*1e4)+' m², hloubka max '+fmt(n.hloubka_max_m,1)+' m'}</div></div>`+
    `<div><div class="eyebrow">odteče z povodí při dešti ${fmt0(P)} mm</div><div class="num" style="font-size:1.4rem">${fmt0(odt)} m³</div><div class="note">povodí k hrázi ${fmt(n.povodi_km2,2)} km²</div></div>`+
    `<div><div class="eyebrow">nádrž pojme</div><div class="num" style="font-size:1.4rem">${pod<1?"pod 1":fmt0(pod)} %</div><div class="note">prázdná nádrž, bez ztrát</div></div></div>`+
    `<p class="note">Hráz by byla ${fmt0(n.delka_hraze_m)} m dlouhá${n.hraz_uzavira?'':' - <b>údolí neuzavře</b>'}.</p>`+
    (odt<1?`<p class="note">Při dešti ${fmt0(P)} mm z povodí po povrchu skoro nic neodteče, vsákne se. Nádrž plní hlavně silnější deště a průtok v potoce (ten model nepočítá) - pro posouzení hráze vyber silnější déšť.</p>`:'')+
    n.varovani.map(v=>`<p class="note" style="color:var(--warn)">! ${v}</p>`).join('');
  $('h-tech').innerHTML = `<b>Vybraná hráz:</b> ${fmt0(n.delka_hraze_m)} m dlouhá kolmo na tok, dno ${fmt(n.kota_dna,1)} m n. m., hladina ${fmt(n.hladina,1)} m n. m.`+
    `${tun?`, sklon dna ${fmt(100*n.profil_odhad.sklon_dna,1)} %, voda vystoupá ${fmt0(n.profil_odhad.delka_vzduti_m)} m proti proudu; objem je rozsah mezi údolím tvaru V a plochým dnem 🤔`:`; kontrola z příčného profilu ${rz(n.profil_odhad.objem_m3)} m³`}.`;
}
$('h-vyska').addEventListener('input',hrazSpocti); $('h-rain').addEventListener('input',hrazSpocti);

['u-n','u-roof','u-paved','u-rain','u-pct'].forEach(id=>$(id).addEventListener('input',renderUzemi));
// tlacitka "co udelaji" s ikonami (stejne ikony jako Můj pozemek)
$('u-pack').innerHTML = UZ_PACK.map(([id,t,ic],k)=>`<button type="button" data-m="${id}" aria-pressed="${k<2}"><span class="ico">${IK(ic)}</span>${t}</button>`).join('');
$('u-pack').addEventListener('click',e=>{ const b=e.target.closest('button[data-m]'); if(!b) return; b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed')!=='true')); renderUzemi(); });
// jeden vyber deste pro celou stranku (kapitoly 1-4)
function uzDestUI(){ const v=$('u-rain').value; const ch=UZ_DEST.map(([k,a,b])=>`<button type="button" data-dest="${k}" aria-pressed="${k===v}" title="${destKdy(k)}">${a} <small>${b}</small></button>`);
  if(!UZ_DEST.some(x=>x[0]===v)) ch.push(`<button type="button" data-dest="${v}" aria-pressed="true" title="${destKdy(v)}">${fmt0(+v)} mm <small>${destKdy(v)}</small></button>`);
  $('u-dest').innerHTML=ch.join(''); }
$('u-rain').addEventListener('input',()=>{ const v=$('u-rain').value, h=$('h-rain'); if([...h.options].some(o=>o.value===v)){ h.value=v; hrazSpocti(); } uzDestUI(); });
document.getElementById('tab-uzemi').addEventListener('click',e=>{ const b=e.target.closest('[data-dest]'); if(b){ const u=$('u-rain'); u.value=b.dataset.dest; u.dispatchEvent(new Event('input')); return; }
  const g=e.target.closest('[data-tab-go3]'); if(g){ e.preventDefault(); document.querySelector(`nav.tabs button[data-tab="${g.dataset.tabGo3}"]`).click(); window.scrollTo({top:0}); return; }
  const a=e.target.closest('.uz-obsah a'); if(a){ e.preventDefault(); const t=document.querySelector(a.getAttribute('href')); if(t) t.scrollIntoView({behavior:'smooth',block:'start'}); } });
uzDestUI();

// ---------- katalog (25. 10. 2026: nacrtky jako v Můj pozemek, skupiny podle mista, dlazdice, nazvy misto kodu)
const KF={misto:new Set(),rozhoduje:new Set(),ucinek:new Set(),fin:new Set(),kde:new Set(),co:new Set()};
kdeButtons('k-kde',KF.kde,()=>renderKatalog()); coButtons('k-co',KF.co,()=>renderKatalog());
const VZOR_R = runoff(VZOR);
// nacrtek ke kazdemu opatreni: zahrada a dum z Můj pozemek (AKCE), ostatni z katalogu
const KAT_IK = {U01:'strom',U02:'dlazba',U03:'pruleh',U04:'okap',U05:'tun',U06:'louka',U07:'zahon',U08:'mlha',U09:'plan',H01:'teplomer',H02:'stin',
  P01:'pas',P02:'pruleh',P03:'pas',P04:'mulc',P05:'pas',P06:'louka',P07:'vetrolam',P08:'cesta',P09:'strom',P10:'drenaz',P11:'plot',P12:'mulc',
  L01:'louka',L02:'louka',L03:'strom',L04:'pramen',LES01:'prehrazka',LES02:'cesta',LES03:'les',LES04:'plot',
  T01:'tun',T02:'tun',T03:'prehrazka',T04:'potok',T05:'pramen',T06:'strom',T07:'nadrz',C01:'pruleh',C02:'prehrazka',C03:'louka',
  M01:'srazkomer',M02:'studna',M03:'vlhkomer',M04:'potok',M05:'teplomer',M06:'ryha'};
const katIk = o => AKCE[o.id] ? AKCE[o.id].i : (KAT_IK[o.id]||'zahon');
// skupiny podle hlavniho mista (predpona kodu); filtr "Kde" dal bere vsechna mista opatreni
const KAT_SK = [['Z','Na zahradě'],['S','Na domě a střeše'],['U','V obci a ve škole'],['P','Na poli'],['L','Na louce a pastvině'],['LES','V lese'],['T','U potoka, tůně a pramene'],['C','U cest, na svazích a ve stržích'],['M','Měř s námi']];
const kodPred = o => o.id.replace(/\d+$/,'')==='H' ? 'U' : o.id.replace(/\d+$/,'');
const kratce = o => o.nazev.split(' (')[0];
const podnazev = o => { const m=o.nazev.match(/\(([^)]*)\)\s*$/); return m ? m[1] : ''; };
const jmenaOp = ids => ids.flatMap(x=>String(x).split('|')).map(id=>byId[id]).filter(Boolean).map(o=>kratce(o).toLowerCase());
function chips(id,obj,key){ $(id).innerHTML=Object.entries(obj).map(([k,v])=>`<button aria-pressed="false" data-k="${k}">${v.split(' (')[0]}</button>`).join('');
  $(id).querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true'; b.setAttribute('aria-pressed',on); on?KF[key].add(b.dataset.k):KF[key].delete(b.dataset.k); renderKatalog();})); }
chips('k-misto',CZ.misto,'misto'); chips('k-rozhoduje',Object.fromEntries(Object.entries(CZ.rozhoduje).filter(([k])=>k!=='zemedelec')),'rozhoduje'); chips('k-ucinek',CZ.ucinek,'ucinek');
$('k-fin').querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true'; b.setAttribute('aria-pressed',on); on?KF.fin.add(b.dataset.f):KF.fin.delete(b.dataset.f); renderKatalog();}));
$('k-reset').addEventListener('click',()=>{ Object.values(KF).forEach(s=>s.clear()); document.querySelectorAll('#tab-katalog [aria-pressed="true"]').forEach(b=>b.setAttribute('aria-pressed','false')); renderKatalog(); });
function katTile(o, co1){
  const jeVzor = o.misto.some(m=>['Z','S'].includes(m)), j=jednoCislo(o, co1, jeVzor?VZOR:null, VZOR_R), pod=podnazev(o), cena=cenaKratce(o);
  const kdo=o.rozhoduje.map(r=>CZ.rozhoduje[r]?CZ.rozhoduje[r].split(' (')[0]:r);
  const kdoT = kdo.length ? (kdo[0]==='jednotlivec na svém pozemku' ? 'udělá každý sám' : 'rozhoduje: '+kdo.map(x=>x.split(' ')[0].replace('jednotlivec','každý')).join(', ')) : '';
  const potr=jmenaOp(o.vazby.potrebuje||[]), syn=jmenaOp(o.vazby.synergie||[]);
  return `<div class="tile kt" id="op-${o.id}"><div class="tile-h"><span class="ico">${IK(katIk(o))}</span><span class="tx">
      <b>${kratce(o)}</b>${pod?`<span class="kt-pod">${pod}</span>`:''}
      ${o.popis?`<span class="proc">${o.popis}</span>`:''}
      <span class="kt-one">${j.t}${j.vzor?' <span class="note">(vzorový dům, 10 mm)</span>':''}</span>
      <span class="tags"><span>${PRAC_IK[o.pracnost]||''} ${PRAC_SL[o.pracnost]||''}</span>${cena?`<span>${cena}</span>`:''}${kdoT?`<span>${kdoT}</span>`:''}${o.povoleni>0?`<span>povolení: ${o.povoleni===2?'úřad':'souhlas'}</span>`:''}${o.ucinky.primarni.includes('B')?'<span class="z">+ život</span>':''}${o.kontext?'<span>velký projekt</span>':''}</span>
    </span></div>
    ${kdeText(o)}
    <details data-k="${o.id}"><summary>Proč a jak</summary><ul>
      ${o.kvantifikace.map(k=>`<li><b>${CZ.ucinek[k.ucinek]||k.ucinek}:</b> ${k.popis} ${ZN[k.znacka]||''}${(k.zdroj||[]).map(z=>D.zdroje[z]?` <a class="src" href="${D.zdroje[z].url||'#'}" target="_blank" rel="noopener">[${D.zdroje[z].nazev.split(',')[0].slice(0,50)}]</a>`:'').join('')}</li>`).join('')}
      ${o.ceny.map(c=>c.hodnota==null&&!c.rozsah?'<li><b>Cena:</b> neověřena</li>':`<li><b>Cena:</b> ${c.polozka} - ${c.hodnota!=null||c.rozsah?(c.hodnota!=null?fmt0(c.hodnota):fmt0(c.rozsah[0])+'-'+fmt0(c.rozsah[1]))+' '+c.jednotka+(c.rok?' ('+c.rok+')':''):'cena neověřena'}${c.pozn?' - '+c.pozn:''}</li>`).join('')}
      <li><b>Z čeho zaplatit:</b> ${finText(o)}</li><li><b>Povolení:</b> ${povText(o)}</li>
      <li><b>Kde:</b> ${o.misto.map(m=>CZ.misto[m]).join(', ')}; <b>rozhoduje:</b> ${kdo.join(', ')}</li>
      ${potr.length?`<li><b>Nejdřív je potřeba:</b> ${potr.join(', ')}</li>`:''}${syn.length?`<li><b>Hodí se k:</b> ${syn.join(', ')}</li>`:''}
      ${o.nedohledano&&o.nedohledano.length?`<li><b>Nedohledáno:</b> ${o.nedohledano.join('; ')}</li>`:''}${o.pozn_poctivost?`<li>${o.pozn_poctivost}</li>`:''}
    </ul><p class="note">Kód v katalogu: ${o.id}</p></details>
    ${jeVzor && EFF[o.id] ? `<a href="#" class="kt-go" data-tab-go4="pozemek">Spočítej u sebe →</a>` : ''}</div>`;
}
const KAT_OPEN = new Set();
function renderKatalog(){
  const list=D.opatreni.filter(o=> (!KF.kde.size||kdeOp(o).some(k=>KF.kde.has(k))) && coMatch(o,KF.co) && (!KF.misto.size||o.misto.some(m=>KF.misto.has(m))) && (!KF.rozhoduje.size||o.rozhoduje.some(m=>KF.rozhoduje.has(m)))
    && (!KF.ucinek.size||[...o.ucinky.primarni,...o.ucinky.vedlejsi].some(u=>KF.ucinek.has(u)))
    && (!KF.fin.has('otevreno')||o.financovani.some(f=>D.programy[f]&&f!=='vlastni'&&progOtevreno(D.programy[f])))
    && (!KF.fin.has('svepomoc')||(o.pracnost===1&&o.povoleni===0)));
  const filtr = Object.values(KF).some(s=>s.size);
  $('k-count').innerHTML = filtr ? `Zobrazeno <b>${list.length}</b> z ${D.opatreni.length} opatření.` : `Všech <b>${D.opatreni.length}</b> opatření podle místa, od nejsnazších.`;
  $('k-reset').hidden = !filtr;
  const otevrene=new Set([...document.querySelectorAll('#k-cards details[open][data-k]')].map(d=>d.dataset.k));
  const co1=[...KF.co][0]||null;
  const sk = KAT_SK.map(([p,t])=>[p,t,list.filter(o=>kodPred(o)===p).sort((a,b)=>(a.pracnost-b.pracnost)||(a.kontext-b.kontext))]).filter(x=>x[2].length);
  $('k-obsah').innerHTML = sk.length<2 ? '' : '<span class="note">Přejít na:</span>' + sk.map(([p,t,l])=>`<a href="#kt-${p}">${t} <small>${l.length}</small></a>`).join('');
  // bez filtru ukaz v kazde skupine jen nejsnazsi opatreni, zbytek na kliknuti (kratsi stranka hlavne na mobilu)
  const LIM = matchMedia('(max-width:600px)').matches ? 3 : 6;
  $('k-cards').innerHTML = sk.map(([p,t,l])=>{ const cel = filtr || KAT_OPEN.has(p) || l.length<=LIM+1, v = cel ? l : l.slice(0,LIM);
    return `<section class="kt-sk" id="kt-${p}"><h3 class="t-h">${t} <span class="note">(${l.length})</span></h3><div class="tiles kt-tiles">${v.map(o=>katTile(o,co1)).join('')}</div>${cel?'':`<button type="button" class="kt-vic" data-sk="${p}">Ukázat další ${l.length-LIM} opatření →</button>`}</section>`; }).join('')
    || '<p class="note">Tomuhle výběru nic neodpovídá. Zruš některý filtr.</p>';
  document.querySelectorAll('#k-cards details[data-k]').forEach(d=>{ if(otevrene.has(d.dataset.k)) d.open=true; });
}
document.getElementById('tab-katalog').addEventListener('click',e=>{
  const g=e.target.closest('[data-tab-go4]'); if(g){ e.preventDefault(); document.querySelector(`nav.tabs button[data-tab="${g.dataset.tabGo4}"]`).click(); window.scrollTo({top:0}); return; }
  const v=e.target.closest('.kt-vic'); if(v){ KAT_OPEN.add(v.dataset.sk); renderKatalog(); return; }
  const a=e.target.closest('.kt-obsah a'); if(a){ const p=a.getAttribute('href').slice(4); if(!KAT_OPEN.has(p)){ KAT_OPEN.add(p); renderKatalog(); } e.preventDefault(); const t=document.querySelector(a.getAttribute('href')); if(t) t.scrollIntoView({behavior:'smooth',block:'start'}); } });
renderKatalog();

// ---------- o modelu
$('konst').innerHTML = `<ul><li>Srážky: ${K.srazky_rocni_mm.hodnota} mm/rok ✅ (${K.srazky_rocni_mm.pozn}); měsíčně I-XII: ${Object.values(D.uzemi.srazky.mesicni_mm).join(', ')} mm; největší denní úhrny ${D.uzemi.srazky.max_denni.map(x=>x[1]+' mm ('+x[0]+')').join(', ')}</li>
<li>Návrhové 6hodinové úhrny Koryčany ✅ (ČVUT/ČHMÚ metodika 2023, rastr 1 km): N2 ${K.navrhovy_dest_6h_korycany.N2_mm}, N5 ${K.navrhovy_dest_6h_korycany.N5_mm}, N10 ${K.navrhovy_dest_6h_korycany.N10_mm}, N20 ${K.navrhovy_dest_6h_korycany.N20_mm}, N50 ${K.navrhovy_dest_6h_korycany.N50_mm}, N100 ${K.navrhovy_dest_6h_korycany.N100_mm} mm; nejčastější průběh C (dva vrcholy, 35 %), přívalový A jen 9 %</li>
<li>N-leté denní úhrny Koryčany (Gumbel 1921-2025, odhad 🤔, jen pro srovnání): N2 ${K.navrhovy_dest_denni_korycany.N2_mm}, N10 ${K.navrhovy_dest_denni_korycany.N10_mm}, N100 ${K.navrhovy_dest_denni_korycany.N100_mm} mm</li>
<li>Území modelu: ${fmt0(D.uzemi.plocha_ha)} ha, CN vážené ${D.uzemi.cn_vazene} (HSP VÚMOP 2026, CC BY-NC), odtok při 20/40/60 mm: ${fmt0(D.uzemi.odtok.P20mm.objem_m3)} / ${fmt0(D.uzemi.odtok.P40mm.objem_m3)} / ${fmt0(D.uzemi.odtok.P60mm.objem_m3)} m³ (SCS-CN, IPS II) ✅ 06_cn.py</li>
<li>Terén a půda po kliku: DMR 5G ČÚZK (5 m), hydrologické skupiny půd VÚMOP 2026 (kde chybí, BPEJ SPÚ podle Janeček 2012); jádro web/jadro.js (docs/JADRO.md)</li>
<li>Návrhový déšť p=0,2: 15 min ${K.navrhovy_dest_p02['15min_mm']} mm, 60 min ${K.navrhovy_dest_p02['60min_mm']} mm, 24 h ${K.navrhovy_dest_p02['24h_mm']} mm ✅ (${K.navrhovy_dest_p02.pozn})</li>
<li>Voda přitékající shora na vybraný pozemek: povodí parcel zpětně po směrech odtoku D8 z DMR 5G (mřížka 5 m) bez parcel samotných, odtok SCS-CN po buňkách podle CN z mapy půd a využití; upozornění od 1 ha cizí plochy nebo údolnice, potok od 0,25 km² 🤔. Ulice, kanalizace a ploty v terénu nejsou, v zástavbě jen nápověda. Nádrž na pozemku (jezírko): 5 % zahrady, 6-40 m², 0,3 m volného prostoru nad hladinou 🤔.</li>
<li>Zelené plochy pozemku: SCS-CN, CN zahrady podle půdy A-D (Janeček 2012 / TR-55 ✅⏳: trávník 39/61/74/80), bez úpravy na sklon (české metodiky ji nemají); u návrhových dešťů vážení CN2/CN3 jako v krajině; roční odtok po dnech z histogramu denních úhrnů ČHMÚ Koryčany 1991-2019. Střechy a zpevněné plochy: součinitel ČSN × (déšť - 1 mm), 1 mm = ztráta smáčením (Ia pro CN 98 podle TR-55 ✅⏳)</li>
<li>Součinitele odtoku C (střechy, zpevněné; sklon &lt;1 / 1-5 / &gt;5 %): ${Object.entries(C).filter(([k,v])=>Array.isArray(v)).map(([k,v])=>k.replaceAll('_',' ')+' '+v.join('/')).join('; ')} ✅</li>
<li>Vsak: prázdné do ${K.vsak.vyprazdneni_max_h} h, ${K.vsak.nad_hladinou_pv_min_m} m nad podzemní vodou, ${K.vsak.odstup_budova_nehydroizolovana_m} m od budovy ✅</li>
<li>USLE: přípustná ztráta půdy od 1. 7. 2026 ${K.usle.Gp_t_ha_rok['od_2026-07-01'].melke}/${K.usle.Gp_t_ha_rok['od_2026-07-01'].ostatni} t/ha/rok ✅ (počítá se v Celé území, kapitola 3)</li></ul>`;
const PROG_SK = [['Bez žádostí',['vlastni','participativni']],['Pro domácnosti',['nzu_rd_2026']],['Pro obec, školu a spolky',['aopk_zmv','opzp_1_3_4','opzp_1_3_1']],['Pro krajinu a zemědělce',['ppk_b','szp_agroles','kopu']]];
$('progs').innerHTML = PROG_SK.map(([t,ks])=>`<h4 class="uz-h4">${t}</h4><div class="om-pg">${ks.filter(k=>D.programy[k]).map(k=>{ const p=D.programy[k], [c,st]=progStav(p);
  return `<div class="om-p"><div class="om-p-h"><b>${p.url?`<a href="${p.url}" target="_blank" rel="noopener">${p.nazev}</a>`:p.nazev}</b><span class="om-st ${c}">${st}</span></div><p>${p.veta||p.pozn||''}</p>${p.overeno?`<p class="note">Ověřeno ${csdK(p.overeno)} ✅</p>`:''}</div>`; }).join('')}</div>`).join('');
document.getElementById('tab-model').addEventListener('click',e=>{ const a=e.target.closest('.uz-obsah a'); if(a){ e.preventDefault(); const t=document.querySelector(a.getAttribute('href')); if(t) t.scrollIntoView({behavior:'smooth',block:'start'}); } });

// ---------- Jak bylo
(function(){
const W=D.pocasi, N=W.normaly, DNY=Object.keys(W.dny).sort();
if(!DNY.length) return;
const MES=['leden','únor','březen','duben','květen','červen','červenec','srpen','září','říjen','listopad','prosinec'];
const dim=(y,m)=>new Date(y,m,0).getDate();
const csd=s=>{const [y,m,d]=s.split('-');return `${+d}. ${+m}. ${y}`;};
const iso=d=>d.toISOString().slice(0,10);
const addD=(s,n)=>{const d=new Date(s+'T00:00:00Z'); d.setUTCDate(d.getUTCDate()+n); return iso(d);};
const dni=n=>n+' '+(n===1?'den':n>=2&&n<=4?'dny':'dní');
const ZDR={K:'ČHMÚ Koryčany',P:'KS Koryčany (Povodí Moravy)',N:'ČHMÚ Nemochovice'};
const R=N.rocniky, LAST=DNY[DNY.length-1], ROK=+LAST.slice(0,4);
const JB={};   // hodnoty z grafu pro texty pribehu
{ const t=new Date(W.vytvoreno.replace('Z',':00Z')), st=isNaN(t)?W.vytvoreno:t.toLocaleString('cs-CZ',{day:'numeric',month:'numeric',hour:'2-digit',minute:'2-digit',timeZone:'Europe/Prague'});
  $('jb-upd').innerHTML=`Poslední den s daty: <b>${csd(LAST)}</b>, staženo ${st}. ČHMÚ zveřejňuje denní data se zpožděním 1-2 dny (den měření končí v 8 ráno), proto tu včerejšek ještě nemusí být.`; }
const veN=n=>(([2,3,4,12,13,14].includes(n)||(n>=20&&n<50)||n>=100)?'ve ':'v ')+n;   // predlozka pred cislovkou
const mean=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:null;
function lin(xs,ys){const n=xs.length,mx=mean(xs),my=mean(ys);let sxy=0,sxx=0;for(let i=0;i<n;i++){sxy+=(xs[i]-mx)*(ys[i]-my);sxx+=(xs[i]-mx)**2;}return sxx?sxy/sxx:0;}
// osy s kulatými hodnotami (0, 250, 500...): dílek 1/2/2,5/5 x 10^k, aby čáry nevypadaly jako konkrétní hodnota
function nice(lo,hi,n){const raw=((hi-lo)||1)/n, p=10**Math.floor(Math.log10(raw)), st=[1,2,2.5,5,10].map(k=>k*p).find(s=>s>=raw-1e-9);
  const a=Math.floor(lo/st+1e-9)*st, b=Math.ceil(hi/st-1e-9)*st, t=[]; for(let v=a;v<=b+st/2;v+=st) t.push(+v.toFixed(6)); return {lo:a,hi:b,t};}
const osy=(L,w,T,h,s,o_)=>{const {right,suf='',col}=o_||{}; let o=''; s.t.forEach(v=>{const y=(T+h-h*(v-s.lo)/(s.hi-s.lo)).toFixed(1);
  if(!right) o+=`<line class="ax" x1="${L}" x2="${L+w}" y1="${y}" y2="${y}"/>`;
  o+=`<text x="${right?L+w+4:L-4}" y="${+y+3}"${right?'':' text-anchor="end"'}${col?` style="fill:var(${col})"`:''}>${fmtN(v)}${suf}</text>`;}); return o;};

// doplněné dny z okolních stanic (13_normaly_pocasi.py): rok se zesvětlí od DOPL_MIN dní, v popisku je vždy
const DOPL_MIN=10, DMK=(cx,y)=>`<circle class="dmk" cx="${(+cx).toFixed(1)}" cy="${(+y).toFixed(1)}" r="1.8"/>`, DOPL=(r,k)=>(R[r]&&R[r].dopl&&R[r].dopl[k])?R[r].dopl[k].dni:0;
const DOPL_T=(r,...ks)=>ks.map(k=>DOPL(r,k)?`; v roce doplněno ${DOPL(r,k)} ${DOPL(r,k)===1?'den':DOPL(r,k)<5?'dny':'dní'} ${k==='P'?'srážek':'teploty'} ze stanice ${R[r].dopl[k].stanice.join(', ')}`:'').join('');
// doplněné dny srážek v konkrétních měsících (pro srovnání ročníků); [[rok, měsíc], ...] -> počet dní
const DOPL_M=list=>list.reduce((a,[r,m])=>a+(((R[r]||{}).dopl||{}).P&&R[r].dopl.P.mesice?(R[r].dopl.P.mesice[m]||0):0),0);
// seznam let jako rozsahy: 1945-1953, 1980, 2010
const roky_=a=>{const o=[];a.forEach(r=>{const l=o[o.length-1]; if(l&&l[1]===r-1) l[1]=r; else o.push([r,r]);}); return o.map(([a,b])=>a===b?a:a+'-'+b).join(', ');};

// ---------- dlouhy pohled 1: rocni srazky 1921-2025 + letosni necely rok
(function(){
  const body=Object.entries(R).filter(([r,z])=>z.P!=null).map(([r,z])=>[+r,z.P]).sort((a,b)=>a[0]-b[0]);
  // letošní neúplný rok: součet denních srážek (zdroj podle zdroj_P) a normál za stejné dny (měsíční normál poměrně)
  let cur=null;
  if(!R[ROK]){ const dd=DNY.filter(d=>d.startsWith(ROK+'-')); let P=0,nP=0,Pn=0; dd.forEach(d=>{const p=W.dny[d][0], m=+d.slice(5,7); Pn+=N.mesic[m].P/dim(ROK,m); if(p!=null){P+=p;nP++;}});
    if(nP>60) cur={r:ROK,P,Pn,do:dd[dd.length-1],n:nP,dni:dd.length}; }
  // 25leté úseky od začátku řady (bez překryvu s posledními 5 lety) a aktuální průměr = posledních 5 úplných let
  const avg_=(a,b)=>mean(body.filter(x=>x[0]>=a&&x[0]<=b).map(x=>x[1])), Rk=body[body.length-1][0], useky=[], akt={a:Rk-4,b:Rk};
  for(let a=body[0][0];a+24<akt.a;a+=25) useky.push({a,b:a+24,P:avg_(a,a+24)});
  akt.P=avg_(akt.a,akt.b);
  JB.p1={cur,body,useky,akt};
  // osa x po letech: chybějící rok = mezera (ne posun ostatních)
  const R0=body[0][0], n=(cur?cur.r:body[body.length-1][0])-R0+1;
  const norm=N.rok.P, Wd=720,Hd=220,L=40,Rr=6,T=12,B=24,w=Wd-L-Rr,h=Hd-T-B, sc=nice(0,Math.max(...body.map(b=>b[1])),4), vmax=sc.hi, bw=w/n, y=v=>T+h-h*v/vmax, X=r=>L+(r-R0)*bw;
  let o=osy(L,w,T,h,sc)+`<text x="${L}" y="${T-3}">mm za rok</text>`;
  const srt=[...body].sort((a,b)=>a[1]-b[1]), nejsussi=new Set(srt.slice(0,3).map(z=>z[0])), nejmokrejsi=new Set(srt.slice(-3).map(z=>z[0]));
  body.forEach(([r,v])=>{const cls=nejsussi.has(r)?'dry':nejmokrejsi.has(r)?'hi':'', dp=DOPL(r,'P');
    if(dp>=DOPL_MIN) o+=DMK(X(r)+bw/2,T+h+4);
    o+=`<rect class="rY ${cls}" x="${X(r).toFixed(1)}" y="${y(v)}" width="${Math.max(1,bw-1).toFixed(1)}" height="${T+h-y(v)}"><title>${r}: ${fmt(v,0)} mm${DOPL_T(r,'P')}</title></rect>`;
    if(r%10===0&&!(cur&&r>=cur.r-6))o+=`<text x="${X(r)+bw/2}" y="${Hd-8}" text-anchor="middle">${r}</text>`;});
  // klouzavý průměr 10 let jen přes 10 po sobě jdoucích let
  const P_=Object.fromEntries(body), p_=''; let p='',prev=null;
  body.forEach(([r])=>{const okno=[]; for(let k=r-9;k<=r;k++) if(P_[k]!=null) okno.push(P_[k]); if(okno.length<10){prev=null;return;}
    p+=(prev===r-1?'L':'M')+(X(r)+bw/2).toFixed(1)+' '+y(mean(okno)).toFixed(1)+' '; prev=r;});
  const dt=cur?cur.do.slice(8,10).replace(/^0/,'')+'. '+cur.do.slice(5,7).replace(/^0/,'')+'.':'';
  if(cur){ const xx=X(cur.r);
    o+=`<rect x="${xx.toFixed(1)}" y="${y(cur.P)}" width="${Math.max(1,bw-1).toFixed(1)}" height="${T+h-y(cur.P)}" style="fill:var(--dry);opacity:.45;stroke:var(--dry);stroke-dasharray:2 2"><title>${cur.r} do ${dt}: ${fmt(cur.P,0)} mm (normál za stejné období ${fmt(cur.Pn,0)} mm)</title></rect>`+
      `<line x1="${xx.toFixed(1)}" x2="${(xx+bw).toFixed(1)}" y1="${y(cur.Pn)}" y2="${y(cur.Pn)}" style="stroke:var(--fg);stroke-width:1.5"><title>normál do ${dt}: ${fmt(cur.Pn,0)} mm</title></line>`+
      `<text x="${xx+bw/2}" y="${Hd-8}" text-anchor="end">${cur.r}*</text>`; }
  o+=`<path class="lT" d="${p}"/>`+useky.map(u=>`<line class="nrm" style="stroke-width:1.6" x1="${X(u.a).toFixed(1)}" x2="${X(u.b+1).toFixed(1)}" y1="${y(u.P)}" y2="${y(u.P)}"><title>průměr ${u.a}-${u.b}: ${fmt(u.P,0)} mm</title></line><text x="${(X(u.a)+2).toFixed(1)}" y="${T+8}">${u.a}-${u.b}: ${fmt(u.P,0)}</text>`).join('')
    +`<line class="nrm" style="stroke-width:2.4;stroke:var(--accent)" x1="${X(akt.a).toFixed(1)}" x2="${X(akt.b+1).toFixed(1)}" y1="${y(akt.P)}" y2="${y(akt.P)}"><title>průměr ${akt.a}-${akt.b}: ${fmt(akt.P,0)} mm</title></line><text x="${X(akt.b+1).toFixed(1)}" y="${T+8}" text-anchor="end" style="fill:var(--accent);font-weight:600">${akt.a}-${akt.b}: ${fmt(akt.P,0)}</text>`;
  // popisky primo v grafu: nejdestivejsi rok od 1950 a letosek
  const mk=body.filter(b=>b[0]>=1950).reduce((a,b)=>b[1]>a[1]?b:a);
  o+=`<text class="ann" x="${(X(mk[0])-3).toFixed(1)}" y="${(y(mk[1])+4).toFixed(1)}" text-anchor="end">${mk[0]}: ${fmt0(mk[1])} mm</text>`;
  if(cur) o+=`<text class="ann" x="${(X(cur.r)-3).toFixed(1)}" y="${(y(cur.P)+4).toFixed(1)}" text-anchor="end">letos zatím ${fmt0(cur.P)} mm</text>`;
  $('jb-l1').innerHTML=o;
  const sucha=body.filter(b=>b[1]<norm*0.75).map(b=>b[0]+(DOPL(b[0],'P')>=DOPL_MIN?' (doplněný)':''));
  const doplR=body.filter(b=>DOPL(b[0],'P')>=DOPL_MIN).map(b=>b[0]), chybi=[]; for(let r=R0;r<=body[body.length-1][0];r++) if(P_[r]==null) chybi.push(r);
  $('jb-l1-n').innerHTML=`${body.length} úplných let, ČHMÚ Koryčany ✅`+(doplR.length?`; roky ${roky_(doplR)} mají chybějící dny doplněné z nejbližší okolní stanice (tečka pod rokem, podrobnosti po najetí na sloupec)`:'')+(chybi.length?`; chybí ${roky_(chybi)}`:'')+`. Průměr ${akt.a}-${akt.b}: <b class="num">${fmt(akt.P,0)} mm</b>; po 25 letech: ${useky.map(u=>`${u.a}-${u.b} ${fmt(u.P,0)} mm`).join(', ')}. Průměr 5 let je jen orientační, jeden mokrý nebo suchý rok ho posune o desítky mm. Normál 1991-2020 (${fmt(norm,0)} mm, srovnávací období podle WMO) zůstává základem pro srovnání letoška. Roční úhrn se dlouhodobě drží; roky pod 75 % normálu: ${sucha.length?sucha.join(', '):'žádné'}.`+
    (cur?` <b>${cur.r}*</b> = neúplný rok do ${dt} (předběžná data, dny bez stanice Koryčany doplněny z KS Koryčany a Nemochovic): <b class="num">${fmt(cur.P,0)} mm</b>, normál za stejné období ${fmt(cur.Pn,0)} mm (černá čárka u sloupce) = ${fmt(100*cur.P/cur.Pn,0)} %.`:'');
})();

// ---------- dlouhy pohled 2: srazky minus vypar a mozny vypar; 3: horko (tropicke a supertropicke dny, tropicke noci, letni maxima) 2001-2025
(function(){
  const body=Object.entries(R).filter(([r,z])=>z.T!=null&&z.bil!=null).map(([r,z])=>({r:+r,T:z.T,E:z.ET0,b:z.bil,d30:z.d30||0,Tx:z.Tx,d35:z.d35,tn:z.tn,lx:z.lx})).sort((a,b)=>a.r-b.r);
  if(!body.length) return;
  // horko nepotřebuje srážky: rok s úplnou teplotou se kreslí, i když chybí bilance (např. 2020)
  const bodyT=Object.entries(R).filter(([r,z])=>z.T!=null).map(([r,z])=>({r:+r,T:z.T,d30:z.d30||0,Tx:z.Tx,d35:z.d35,tn:z.tn,lx:z.lx})).sort((a,b)=>a.r-b.r);
  const LN=N.leto_normal, maH=bodyT.some(b=>b.d35!=null);   // nová pole z 13_normaly_pocasi.py (22. 10. 2026); dokud neproběhne, kreslí se jen tropické dny
  // letošní neúplný rok z denních dat (1. 1. až poslední den): srážky minus výpar a výpar jako součet do data; horko z denních maxim a minim
  let cur=null;
  if(!R[ROK]){ const dd=DNY.filter(d=>d.startsWith(ROK+'-')); let P=0,E=0,nb=0,d30=0,d35=0,tn=0,tx=null,lx=[]; dd.forEach(d=>{const [p,z,T_,Tn,Tx,e]=W.dny[d]; const m=+d.slice(5,7); if(p!=null&&e!=null){P+=p;E+=e;nb++;} if(Tx!=null){if(Tx>=30)d30++; if(Tx>=35)d35++; if(!tx||Tx>tx[1])tx=[d,Tx]; if(m>=6&&m<=8)lx.push(Tx);} if(Tn!=null&&Tn>=20)tn++;});
    if(nb>60) cur={r:ROK,b:P-E,E,d30,d35,tn,Tx:tx,lx:lx.length>=89?mean(lx):null,do:dd[dd.length-1],n:nb}; }
  const dt=cur?cur.do.slice(8,10).replace(/^0/,'')+'. '+cur.do.slice(5,7).replace(/^0/,'')+'.':'';
  // osa x po letech (chybějící rok = mezera, ne posun); I(b) = pořadí roku od prvního
  const R0=body[0].r, I=b=>b.r-R0, n=(cur?cur.r:body[body.length-1].r)-R0+1, Wd=720, L=40, Rr=40, w=Wd-L-Rr, bw=w/n, x=i=>L+(i+.5)*bw;
  const roky=(Hd)=>body.map(b=>b.r%5===0&&!(cur&&b.r>=cur.r-2)?`<text x="${x(I(b))}" y="${Hd-8}" text-anchor="middle">${b.r}</text>`:'').join('')+(cur?`<text x="${x(I(cur))}" y="${Hd-8}" text-anchor="middle">${cur.r}*</text>`:'');
  const txt=t=>t?`, nejteplejší den ${csd(t[0])} ${fmt(t[1],1)} °C`:'';
  // --- voda: sloupce srážky minus výpar, čára možný výpar
  { const Hd=220,T=12,B=24,h=Hd-T-B;
    const sc=nice(Math.min(0,...body.map(b=>b.b),cur?cur.b:0), Math.max(...body.map(b=>b.E),cur?cur.E:0), 7), y=v=>T+h-h*(v-sc.lo)/(sc.hi-sc.lo);
    let o=osy(L,w,T,h,sc)+`<line class="ax" x1="${L}" x2="${L+w}" y1="${y(0)}" y2="${y(0)}" style="stroke:var(--fg)"/>`;
    body.forEach(b=>{const dp=Math.max(DOPL(b.r,'P'),DOPL(b.r,'T'))>=DOPL_MIN; if(dp) o+=DMK(L+(I(b)+.5)*bw,T+h+4); o+=`<rect x="${(L+I(b)*bw).toFixed(1)}" y="${Math.min(y(0),y(b.b))}" width="${Math.max(1,bw-1).toFixed(1)}" height="${Math.abs(y(0)-y(b.b))}" style="fill:var(${b.b<0?'--dry':'--ok'});opacity:.8"><title>${b.r}: ${b.b<0?'chybělo':'zbylo'} ${fmt(Math.abs(b.b),0)} mm (možný výpar ${fmt(b.E,0)} mm)${DOPL_T(b.r,'P','T')}</title></rect>`;});
    o+=`<path class="lE" d="${body.map((b,i)=>(i&&b.r-body[i-1].r===1?'L':'M')+x(I(b)).toFixed(1)+' '+y(b.E).toFixed(1)).join(' ')}"/>`;
    if(cur){ const i=I(cur);
      o+=`<rect x="${(L+i*bw).toFixed(1)}" y="${Math.min(y(0),y(cur.b))}" width="${Math.max(1,bw-1).toFixed(1)}" height="${Math.abs(y(0)-y(cur.b))}" style="fill:var(--dry);opacity:.45;stroke:var(--dry);stroke-dasharray:2 2"><title>${cur.r} do ${dt}: chybí ${fmt(-cur.b,0)} mm, možný výpar ${fmt(cur.E,0)} mm (neúplný rok)</title></rect>`+
        `<circle cx="${x(i)}" cy="${y(cur.E)}" r="3" style="fill:none;stroke:var(--soil);stroke-width:1.4"><title>možný výpar ${cur.r} do ${dt}: ${fmt(cur.E,0)} mm</title></circle>`; }
    const ann=(xx,yy,t,a)=>`<text class="ann" x="${xx.toFixed(1)}" y="${yy.toFixed(1)}" text-anchor="${a||'middle'}">${t}</text>`;
    const nh=body.reduce((a,b)=>b.b<a.b?b:a); o+=ann(x(I(nh)), y(nh.b)+13, `${nh.r}: ${fmt0(nh.b)} mm`);
    { const nl=body.reduce((a,b)=>b.b>a.b?b:a); if(nl.b>=0) o+=ann(x(I(nl)), y(nl.b)-5, `${nl.r}: +${fmt0(nl.b)} mm`); }   // jen nejvetsi prebytek, ostatni v popisku po najeti
    if(cur) o+=ann(L+I(cur)*bw-4, y(cur.b)+4, `letos ${fmt0(cur.b)} mm`,'end');
    o+=ann(L+4, y(body[0].E)-7, 'možný výpar', 'start');
    $('jb-l2').innerHTML=o+roky(Hd)+`<text x="${L}" y="${T-3}">mm za rok</text>`;
  }
  // --- horko: počty dní jako body (levá osa), letní maxima jako čára (pravá osa)
  { const Hd=210,T=12,B=24,h=Hd-T-B, body=bodyT;
    const all=body.concat(cur?[cur]:[]), lxs=body.some(b=>b.lx!=null)?all.map(b=>b.lx).filter(v=>v!=null):[];   // čára letních maxim jen s historií
    const sd=nice(0,Math.max(...all.map(b=>b.d30)),4), yd=v=>T+h-h*v/sd.hi;
    const st=lxs.length?nice(Math.min(...lxs)-.5,Math.max(...lxs)+.5,4):null, yt=v=>T+h-h*(v-st.lo)/(st.hi-st.lo);
    let o=osy(L,w,T,h,sd,{col:'--bad'})+(st?osy(L,w,T,h,st,{right:true,col:'--warn',suf:'°'}):'');
    const k=lin(body.map(b=>b.r),body.map(b=>b.d30)), q=mean(body.map(b=>b.d30))-k*mean(body.map(b=>b.r));
    o+=`<line x1="${x(I(body[0]))}" x2="${x(I(body[body.length-1]))}" y1="${yd(q+k*body[0].r)}" y2="${yd(q+k*body[body.length-1].r)}" style="stroke:var(--bad);stroke-width:1.2;stroke-dasharray:5 3;opacity:.5"><title>trend ${k>0?'+':''}${fmt(k*10,1)} tropického dne za 10 let</title></line>`;
    if(st){ let p='',on=null; all.forEach(b=>{ if(b.lx==null){on=null;return;} p+=(on===b.r-1?'L':'M')+x(I(b)).toFixed(1)+' '+yt(b.lx).toFixed(1)+' '; on=b.r;}); o+=`<path class="lT" d="${p}"/>`;
      all.forEach(b=>{ if(b.lx!=null) o+=`<circle cx="${x(I(b))}" cy="${yt(b.lx)}" r="6" style="fill:transparent"><title>${b.r}${b===cur?'*':''}: průměr nejvyšších teplot dne v létě ${fmt(b.lx,1)} °C${LN&&LN.Tmax!=null?' (průměr 2001-2025: '+fmt(LN.Tmax,1)+' °C)':''}</title></circle>`;}); }
    const tip=b=>`${b.r}${b===cur?'* do '+dt:''}: ${b.d30} tropických dní${b.d35!=null?', '+b.d35+' supertropických':''}${b.tn!=null?', '+b.tn+' tropických nocí':''}${txt(b.Tx)}${b===cur?'':DOPL_T(b.r,'T')}`;
    all.forEach(b=>{const op=b===cur?';opacity:.5':'', cx=x(I(b)); if(b!==cur&&DOPL(b.r,'T')>=DOPL_MIN) o+=DMK(cx,T+h+5);
      o+=`<circle cx="${cx}" cy="${yd(b.d30)}" r="3.6" style="fill:var(--bad)${op}"><title>${tip(b)}</title></circle>`;
      if(b.d35){const y=yd(b.d35); o+=`<path d="M${cx} ${y-4}L${cx+4} ${y}L${cx} ${y+4}L${cx-4} ${y}Z" style="fill:var(--hot)${op}"><title>${tip(b)}</title></path>`;}
});
    const mx=body.reduce((a,b)=>b.d30>a.d30?b:a); o+=`<text class="ann" x="${(x(I(mx))-7).toFixed(1)}" y="${(yd(mx.d30)+4).toFixed(1)}" text-anchor="end">${mx.r}: ${mx.d30} dní</text>`;
    if(cur) o+=`<text class="ann" x="${(x(I(cur))-7).toFixed(1)}" y="${(yd(cur.d30)+24).toFixed(1)}" text-anchor="end">letos ${cur.d30}${cur.d35?`, z toho ${cur.d35} nad 35 °C`:''}</text>`;
    $('jb-l3').innerHTML=o+roky(Hd)+`<text x="${L}" y="${T-3}" style="fill:var(--bad)">počet dní za rok</text>`+(st?`<text x="${L+w}" y="${T-3}" text-anchor="end" style="fill:var(--warn)">°C</text>`:'');
    if(!maH) $('jb-l3-leg').querySelectorAll('span').forEach((s,i)=>{ if(i===1||s.classList.contains('jb-leto')) s.style.display='none'; });
  }
  const xs=body.map(b=>b.r), tr=k=>lin(xs,body.map(b=>b[k]))*10;
  const prv=body.filter(b=>b.r<=2010), pos=body.filter(b=>b.r>=ROK-10);
  const kar=(cls,n,a,b,j,d)=>`<div class="jb-card ${cls}"><div class="eyebrow">${n}</div><div class="big num">${a}<small style="font-size:.9rem;font-weight:400"> ${j}</small></div><div class="cmp">${b}</div><div class="src">${d}</div></div>`;
  const nejt=bodyT.filter(b=>b.Tx).reduce((a,b)=>b.Tx[1]>a.Tx[1]?b:a);
  const trS=(v,d,j)=>`trend <b>${v>0?'+':''}${fmt(v,d)} ${j} za 10 let</b>`, srv=(k,d,j,dt)=>`2001-2010: ${fmt(mean(prv.map(b=>b[k])),d)} ${j}; ${trS(tr(k),dt,j)}`;
  $('jb-trend-v').innerHTML=
    kar('e','Možný výpar',fmt(mean(pos.map(b=>b.E)),0),srv('E',0,'mm',0),'mm/rok',`průměr ${ROK-10}-${ROK-1}`)+
    kar('b','Srážky minus výpar',fmt(mean(pos.map(b=>b.b)),0),srv('b',0,'mm',0),'mm/rok',`průměr ${ROK-10}-${ROK-1}; záporné = voda chybí`);
  const xsT=bodyT.map(b=>b.r), trT=k=>lin(xsT,bodyT.map(b=>b[k]))*10, prvT=bodyT.filter(b=>b.r<=2010), posT=bodyT.filter(b=>b.r>=ROK-10);
  const srvT=(k,d,j,dt)=>`2001-2010: ${fmt(mean(prvT.map(b=>b[k])),d)} ${j}; ${trS(trT(k),dt,j)}`;
  const posH=posT.filter(b=>b.d35!=null), prvH=prvT.filter(b=>b.d35!=null), bodyH=bodyT.filter(b=>b.d35!=null), trH=k=>lin(bodyH.map(b=>b.r),bodyH.map(b=>b[k]))*10;
  const srvH=(k,d,j)=>`2001-2010: ${fmt(mean(prvH.map(b=>b[k])),d)} ${j}; ${trS(trH(k),d+1,j)}`;
  const posL=posT.filter(b=>b.lx!=null), bodyL=bodyT.filter(b=>b.lx!=null);
  $('jb-trend').innerHTML=
    kar('t','Průměrná teplota',fmt(mean(posT.map(b=>b.T)),1),srvT('T',1,'°C',2),'°C',`průměr dne i noci za celý rok, ${ROK-10}-${ROK-1}`)+
    (posL.length?kar('t','Letní maxima',fmt(mean(posL.map(b=>b.lx)),1),`2001-2010: ${fmt(mean(prvT.filter(b=>b.lx!=null).map(b=>b.lx)),1)} °C; ${trS(lin(bodyL.map(b=>b.r),bodyL.map(b=>b.lx))*10,2,'°C')}`,'°C',`průměr nejvyšších teplot dne VI-VIII, ${ROK-10}-${ROK-1}`+(cur&&cur.lx!=null?`; léto ${ROK} ${fmt(cur.lx,1)} °C`:'')):'')+
    kar('p','Tropické dny',fmt(mean(posT.map(b=>b.d30)),0),srvT('d30',0,'dní',1),'za rok',`nejvíc ${bodyT.reduce((a,b)=>b.d30>a.d30?b:a).r} (${bodyT.reduce((a,b)=>b.d30>a.d30?b:a).d30}); nejteplejší den ${csd(nejt.Tx[0])} ${fmt(nejt.Tx[1],1)} °C`)+
    (posH.length?kar('s','Supertropické dny',fmt(mean(posH.map(b=>b.d35)),1),srvH('d35',1,'dne'),'za rok',`≥ 35 °C; nejvíc ${bodyH.reduce((a,b)=>b.d35>a.d35?b:a).r} (${bodyH.reduce((a,b)=>b.d35>a.d35?b:a).d35})`+(cur?`; ${ROK}: ${cur.d35}`:''))+
      kar('n','Tropické noci',fmt(mean(posH.map(b=>b.tn)),1),srvH('tn',1,'noci'),'za rok',`minimum ≥ 20 °C; nejvíc ${bodyH.reduce((a,b)=>b.tn>a.tn?b:a).r} (${bodyH.reduce((a,b)=>b.tn>a.tn?b:a).tn})`+(cur?`; ${ROK}: ${cur.tn}`:'')):'');
  const w10=body.filter(b=>b.b<0).length;
  const nejh=body.reduce((a,b)=>b.b<a.b?b:a);
  const dV=body.filter(b=>Math.max(DOPL(b.r,'P'),DOPL(b.r,'T'))>=DOPL_MIN).map(b=>b.r), dH=bodyT.filter(b=>DOPL(b.r,'T')>=DOPL_MIN).map(b=>b.r);
  const dTxt=a=>a.length?` Roky ${roky_(a)} mají chybějící dny doplněné z okolní stanice (tečka pod rokem, podrobnosti po najetí).`:'';
  $('jb-l2-n').innerHTML=`Srážky Koryčany minus možný výpar (Penman-Monteith z měření Nemochovic a slunečního svitu okolních stanic), ${body[0].r}-${body[body.length-1].r} (ČHMÚ ✅, výpočet výparu 📄).`+dTxt(dV)+` Srážky nepokryly výpar ${w10===body.length?'ani v jednom':veN(w10)} z ${body.length} úplných let; nejvíc chybělo ${nejh.r} (${fmt(-nejh.b,0)} mm).`+
    (cur?` <b>${cur.r}*</b> = neúplný rok do ${dt} (předběžná data): chybí už ${fmt(-cur.b,0)} mm${cur.b<nejh.b?' - víc než za celý rok '+nejh.r:''}, možný výpar ${fmt(cur.E,0)} mm (kroužek).`:'');
  $('jb-l3-n').innerHTML=`ČHMÚ Nemochovice (8 km) ✅, ${bodyT[0].r}-${bodyT[bodyT.length-1].r} (${bodyT.length} úplných let). Tropický den = nejvyšší teplota dne aspoň 30 °C, supertropický aspoň 35 °C, tropická noc = teplota neklesne pod 20 °C (prahy ČHMÚ ✅).${dTxt(dH)} Letní maxima = průměr nejvyšších teplot dne v červnu až srpnu; líp ukazují horko než průměrná teplota, ve které je i noc a zima. Najetím na bod uvidíš podrobnosti a nejteplejší den roku.`+
    (cur?` <b>${cur.r}*</b> = předběžná data do ${dt}: ${cur.d30} tropických, ${cur.d35} supertropických dní, ${cur.tn} tropických nocí${txt(cur.Tx)}${cur.lx!=null?', letní maxima '+fmt(cur.lx,1)+' °C':''}.`+
      (()=>{const rek=[], mx=k=>Math.max(...bodyT.filter(b=>b[k]!=null).map(b=>b[k]));
        if(maH&&cur.d35>mx('d35')) rek.push(`supertropických dní víc než v kterémkoli roce od ${bodyT[0].r} (dosud nejvíc ${mx('d35')})`);
        if(maH&&cur.d30>mx('d30')) rek.push(`tropických dní víc než v kterémkoli roce od ${bodyT[0].r}`);
        if(cur.lx!=null&&bodyT.some(b=>b.lx!=null)&&cur.lx>mx('lx')) rek.push(`nejteplejší léto řady (dosud ${fmt(mx('lx'),1)} °C)`);
        return rek.length?` <b>Rekord: ${rek.join('; ')}.</b>`:'';})():'')+
    (maH?'':' <i>Supertropické dny, tropické noci a letní maxima za minulé roky se právě přepočítávají.</i>');
  JB.p2={cur,body,bodyT,nejh};
})();

// ---------- Jak bylo jako datovy pribeh (22. 10. 2026): klicova cisla, texty kapitol, vysvetleni, lijaky, letosek, vyzva
(function(){
  const p1=JB.p1, p2=JB.p2; if(!p1||!p2) return;
  const A=p1.akt, U0=p1.useky[0];
  const bT=p2.bodyT, bV=p2.body, rng=(arr,a,b,k)=>mean(arr.filter(x=>x.r>=a&&x.r<=b&&x[k]!=null).map(x=>x[k]));
  const trE=lin(bV.map(b=>b.r),bV.map(b=>b.E))*10, d30a=rng(bT,2001,2010,'d30'), d30b=rng(bT,ROK-10,ROK-1,'d30');
  $('jb-rok').textContent=ROK;
  const kc=(n,c,t)=>`<div class="jb-k"><div class="num" style="color:var(${c})">${n}</div><div>${t}</div></div>`;
  const trT=lin(bV.map(b=>b.r),bV.map(b=>b.T))*10, P25=mean(p1.body.filter(b=>b[0]>=bV[0].r&&b[0]<=bV[bV.length-1].r).map(b=>b[1])), obdT=`${bV[0].r}-${bV[bV.length-1].r}`;
  const sgn=v=>(v>0?'+':v<0?'-':'')+fmt(Math.abs(v),1);
  $('jb-lede').innerHTML=`V letech ${U0.a}-${U0.b} napršelo za rok průměrně ${fmt0(U0.P)} mm, v letech ${A.a}-${A.b} ${fmt0(A.P)} mm. Od roku ${bV[0].r} se ale otepluje o ${fmt(Math.abs(trT),1)} °C za každých deset let. Teplejší vzduch si bere víc vody. Proto dává smysl zkusit odtékající vodu na katastru Koryčan zadržet a nechat vsáknout.`;
  $('jb-key').innerHTML=kc(`${fmt0(A.P)} mm`,'--water',`naprší v průměru za rok (${A.a}-${A.b}). V letech ${U0.a}-${U0.b} to bylo v průměru ${fmt0(U0.P)} mm.`)
    +kc(`${sgn(trT)} °C`,'--soil',`za každých 10 let: tak se mění průměrná roční teplota (${obdT}, ČHMÚ Nemochovice).`)
    +kc(`${fmt0(d30a)} → ${fmt0(d30b)}`,'--bad',`tropických dní za rok: průměr 2001-2010 proti ${ROK-10}-${ROK-1}.`);
  // kapitola 3: merene prameny a prutok (data/hydro_rocni.json)
  const graf=(id,z,cls,dec,osa='litry za sekundu',jed='l/s',y0=0)=>{ const b=Object.entries(z.roky).map(([r,v])=>[+r,v]).sort((a,c)=>a[0]-c[0]), R0=b[0][0], n=b[b.length-1][0]-R0+1;
    const Wd=720,Hd=200,L=40,T=14,B=24,w=Wd-L-6,h=Hd-T-B, sc=nice(y0,Math.max(...b.map(x=>x[1])),4), y=v=>T+h-h*(v-sc.lo)/(sc.hi-sc.lo), bw=w/n, X=r=>L+(r-R0)*bw, P_=Object.fromEntries(b);
    let o=osy(L,w,T,h,sc)+`<text x="${L}" y="${T-3}">${osa}</text>`, p='', prev=null;
    b.forEach(([r,v])=>{ o+=`<rect x="${X(r).toFixed(1)}" y="${y(v).toFixed(1)}" width="${Math.max(1,bw-1).toFixed(1)}" height="${(T+h-y(v)).toFixed(1)}" style="fill:var(${cls})"><title>${r}: ${fmt(v,dec)} ${jed}</title></rect>`;
      if(r%10===0) o+=`<text x="${(X(r)+bw/2).toFixed(1)}" y="${Hd-8}" text-anchor="middle">${r}</text>`;
      const okno=[]; for(let k=r-9;k<=r;k++) if(P_[k]!=null) okno.push(P_[k]); if(okno.length<10){prev=null;return;}
      p+=(prev===r-1?'L':'M')+(X(r)+bw/2).toFixed(1)+' '+y(mean(okno)).toFixed(1)+' '; prev=r; });
    $(id).innerHTML=o+`<path class="lT" d="${p}"/>`; };
  const HY=D.hydro, pr=HY&&HY.prameny.PB0425, ky=HY&&HY.prutoky['483100'];
  if(pr&&ky){
    const f2=v=>fmt(v,2), tp=pr.trend, tk=ky.trend, pct=t=>fmt0(100*t.poslednich_10[2]/t.prvnich_10[2]), ob=a=>`${a[0]}-${a[1]}`;
    $('jb-key').innerHTML+=kc(`${f2(tp.prvnich_10[2])} → ${f2(tp.poslednich_10[2])} l/s`,'--water',`dává pramen u Koryčan: průměr ${ob(tp.prvnich_10)} proti ${ob(tp.poslednich_10)} (měření ČHMÚ).`);
    $('jb-lede').innerHTML=$('jb-lede').innerHTML.replace('Teplejší vzduch si bere víc vody.', `Teplejší vzduch si bere víc vody. Měřený pramen v Chřibech nad Koryčany dává dnes ${pct(tp)} % toho, co v 80. letech, a potokem přitéká do přehrady ${pct(tk)} % vody proti letům ${ob(tk.prvnich_10)}.`);
    const dalsi=Object.entries(HY.prameny).filter(([k])=>k!=='PB0425').map(([k,z])=>`${z.nazev} (${z.km.toLocaleString('cs-CZ')} km) z ${f2(z.trend.prvnich_10[2])} na ${f2(z.trend.poslednich_10[2])} l/s`);
    $('jb-ch-h').innerHTML=`Že vody ubývá, je vidět na měření. Pramen v Chřibech nad Koryčany dával v letech ${ob(tp.prvnich_10)} v průměru ${f2(tp.prvnich_10[2])} litru za sekundu, v letech ${ob(tp.poslednich_10)} jen ${f2(tp.poslednich_10[2])} litru. Stejně slábnou i další měřené prameny v okolí: ${dalsi.join(', ')}. Kyjovka přiváděla do přehrady v letech ${ob(tk.prvnich_10)} v průměru ${fmt0(tk.prvnich_10[2])} litrů za sekundu, v letech ${ob(tk.poslednich_10)} už jen ${fmt0(tk.poslednich_10[2])}. Deště přitom neubylo.`;
    graf('jb-h1',pr,'--water',2); graf('jb-h2',ky,'--chip',0);
    const pv=t=>t.p<0.001?'pod 0,001':fmt(t.p,3);
    $('jb-h-n').innerHTML=`Měření ČHMÚ ✅ (otevřená data hydrologie, zpracováno ${HY.vytvoreno.split('-').reverse().map(Number).join('. ')}). Pramen Koryčany ${Object.keys(pr.roky)[0]}-${Object.keys(pr.roky).pop()}: pokles o ${f2(-tp.za_10_let)} l/s za deset let, průkazný (p ${pv(tp)}). Kyjovka nad nádrží ${Object.keys(ky.roky)[0]}-${Object.keys(ky.roky).pop()}: pokles o ${fmt0(-tk.za_10_let)} l/s za deset let (p ${pv(tk)}). Měření říká, že vody ubývá, ne proč. Srážky se nezměnily; nabízí se vyšší teplota a výpar, roli ale může hrát i stav lesa, odběry vody nebo úprava jímání pramene 🤔.`;
  } else { ['jb-ch-h','jb-h-n'].forEach(i=>$(i).textContent='Data o pramenech se nepodařilo načíst.'); }
  // zpresneni vyparu: Penman-Monteith a dlouha rada (data/vypar_rocni.json)
  const VP=D.vypar;
  if(VP){ const K=VP.kontroly, m=K.korycany_metody, b=K.bilance_korycany, km=VP.kromeriz.trend, ho=VP.holesov, ob=a=>`${a[0]}-${a[1]}`, sl=VP.slozky, vy=K.vyparomer_kromeriz;
    $('jb-vyp-box').hidden=false; const pv=t=>t.p<0.001?'pod 0,001':fmt(t.p,3);
    $('jb-vyp').innerHTML=`<b>Výparu přibývá.</b> V Kroměříži, kde se všechno potřebné měří od 50. let, vzrostl možný výpar z ${fmt0(km.prvnich_10[2])} mm za rok (${ob(km.prvnich_10)}) na ${fmt0(km.poslednich_10[2])} mm (${ob(km.poslednich_10)}). Je tepleji, vzduch je sušší a slunce svítí déle.`;
    graf('jb-v1',VP.kromeriz,'--soil',0,'mm za rok','mm');
    $('jb-vyp-n').innerHTML=`<b>Metoda.</b> Možný výpar počítáme podle FAO-56 metodou Penman-Monteith 📄 z denních měření ČHMÚ ✅: teplota, vlhkost vzduchu a vítr z Nemochovic (8 km), sluneční svit z nejbližší stanice, která ten den měřila (Staré Město, Kroměříž, Strážnice, Holešov). Vítr se měří v 10 m a přepočítává na 2 m, záření se odhaduje ze slunečního svitu.`
      +` <b>Čím je ověřená.</b> Záření odhadnuté ze svitu se od měřeného v Holešově (${K.zareni_holesov.dni} dní) liší v průměru o ${fmt(Math.abs(K.zareni_holesov.odhad_025_050_MJ_den-K.zareni_holesov.mereno_MJ_den),2)} MJ/m² za den. Výparoměr v Kroměříži (${vy.mesicu} měsíců, ${vy.obdobi[0]}-${vy.obdobi[1]}) naměřil v průměru ${fmt(vy.vyparomer_mm_mes,0)} mm za měsíc, tato metoda dává ${fmt(vy.pm_mm_mes,0)} mm; výparoměr měří volnou hladinu, ne trávník, srovnání je orientační.`
      +` <b>Proč se čísla změnila.</b> Do 15. 11. 2026 jsme počítali jen z teplot (Hargreaves-Samani). Ta metoda dávala pro Koryčany ${fmt0(m.hs_mm)} mm za rok, o ${fmt0(100*(m.hs_mm-m.pm_mm)/m.pm_mm)} % víc než ${fmt0(m.pm_mm)} mm z úplných měření, a proti výparoměru vycházela ${fmt(vy.hs_mm_mes,0)} mm za měsíc. Se starou metodou vycházel minus ${veN(b.hs_let_v_minusu)} z ${b.n} let, s přesnější ${veN(b.pm_let_v_minusu)}.`
      +` <b>Jak jistý je růst.</b> Kroměříž ${km.od}-${km.do}: o ${fmt0(km.za_10_let)} mm za deset let, průkazně (p ${pv(km)}); Holešov ${ho.od}-${ho.do}: ${fmt0(ho.za_10_let)} mm za deset let (p ${pv(ho)}). V Kroměříži se za deset let mění teplota o ${sl.kromeriz_T.za_10_let>0?'+':''}${fmt(sl.kromeriz_T.za_10_let,1)} °C, vlhkost vzduchu o ${fmt(sl.kromeriz_H.za_10_let,1)} % a vítr o ${fmt(sl.kromeriz_F.za_10_let,2)} m/s (slabší vítr výpar snižuje); slunečního svitu v Holešově přibývá o ${fmt0(sl.holesov_SSV.za_10_let)} hodin. Pro Koryčany je řada krátká (${VP.korycany_pm.od}-${VP.korycany_pm.do}): ${VP.korycany_pm.za_10_let>0?'+':''}${fmt0(VP.korycany_pm.za_10_let)} mm za deset let, neprůkazně (p ${pv(VP.korycany_pm)}). Srážky minus výpar se v Koryčanech za ${obdT} průkazně nemění.`;
  }
  // kapitola 1
  const pMin=p1.body.reduce((a,b)=>b[1]<a[1]?b:a), pMax=p1.body.reduce((a,b)=>b[1]>a[1]?b:a);
  $('jb-ch1').innerHTML=`V Koryčanech je historický normál <b>${fmt0(N.rok.P)} mm za rok</b> (1991-2020 je srovnávací období podle WMO). Před sto lety to bylo ${fmt0(U0.P)} mm (${U0.a}-${U0.b}). Mokré a suché roky se střídají, ale deště za rok dlouhodobě neubývá ani nepřibývá.`;
  $('jb-ch1-z').innerHTML=`Srážky se v Koryčanech měří přes sto let (stanice ČHMÚ, řada od roku ${p1.body[0][0]}). Jednotlivé roky se liší od ${fmt0(pMin[1])} mm (${pMin[0]}) po ${fmt0(pMax[1])} mm (${pMax[0]}). Oranžová čára je klouzavý průměr, tedy průměr vždy z posledních deseti let; drží se kolem 600 mm. Čárkované úseky jsou průměry vždy za 25 let (${p1.useky.map(u=>`${u.a}-${u.b}: ${fmt0(u.P)} mm`).join(', ')}), barevný úsek vpravo průměr posledních 5 let.`;
  // box 1: kam mizi dest
  const zizen=N.rok.ET0-P25;
  $('jb-box1').innerHTML=`V letech ${obdT} napršelo na metr čtvereční v průměru ${fmt0(P25)} litrů za rok. Slunce, teplo a vítr by ale dokázaly odpařit v průměru ${fmt0(N.rok.ET0)} litrů, kdyby voda byla. Tomu rozdílu říkáme žízeň krajiny. Vypaří se jen tolik, kolik vody opravdu je. Čím je půda sušší, tím méně má co odpařit a tím víc rostliny strádají. Co steče do kanálu, krajině chybí.`;
  $('jb-il-p').textContent=`naprší ${fmt0(P25)} mm`; $('jb-il-e').textContent=`vypařit ${fmt0(N.rok.ET0)} mm`; $('jb-il-d').textContent=`žízeň o ${fmt0(zizen)} mm větší`;
  // kapitola 2
  const plus=bV.filter(b=>b.b>=0).map(b=>b.r), cur=p2.cur, nejh=p2.nejh;
  $('jb-ch2').innerHTML=`V letech ${obdT} napršelo v průměru ${fmt0(P25)} mm za rok a mohlo by se vypařit ${fmt0(N.rok.ET0)} mm. ${veN(bV.length-plus.length).replace(/^v/,'V')} z ${bV.length} let bylo deště méně, než kolik by se mohlo vypařit. Rozhoduje léto: od dubna do srpna chybí voda skoro každý rok.`
    +(cur?` Letos do ${cur.do.slice(8,10).replace(/^0/,'')}. ${cur.do.slice(5,7).replace(/^0/,'')}. zatím chybí <b>${fmt0(-cur.b)} mm</b> (předběžně).`:'');
  // box 2: rocni chod z mesicnich normalu
  const M=[1,2,3,4,5,6,7,8,9,10,11,12].map(m=>N.mesic[m].bil), zima=[9,10,11,12,1,2,3].reduce((a,m)=>a+N.mesic[m].bil,0), leto=[4,5,6,7,8].reduce((a,m)=>a+N.mesic[m].bil,0);
  $('jb-zima').textContent=`Od září do března u nás naprší asi o ${fmt0(zima)} mm víc, než se může vypařit. Půda se nasytí a přebytek prosakuje dolů k podzemní vodě a do studní.`;
  $('jb-leto').textContent=`Od dubna do srpna by se mohlo vypařit o ${fmt0(-leto)} mm víc, než naprší. Rostliny si berou vodu ze zásoby v půdě. Letní déšť spotřebují hned a do hloubky nedojde.`;
  { const Wd=720,Hd=190,L=36,T=14,B=24,w=Wd-L-6,h=Hd-T-B, sc=nice(Math.min(...M),Math.max(...M),4), y=v=>T+h-h*(v-sc.lo)/(sc.hi-sc.lo), bw=w/12;
    const MZ=['led','úno','bře','dub','kvě','čer','čvc','srp','zář','říj','lis','pro'];
    let o=osy(L,w,T,h,sc)+`<line x1="${L}" x2="${L+w}" y1="${y(0)}" y2="${y(0)}" style="stroke:var(--fg)"/>`;
    M.forEach((v,i)=>{const x=L+i*bw+bw*.15, ww=bw*.7; o+=`<rect x="${x.toFixed(1)}" y="${Math.min(y(0),y(v)).toFixed(1)}" width="${ww.toFixed(1)}" height="${Math.abs(y(0)-y(v)).toFixed(1)}" style="fill:var(${v<0?'--dry':'--water'})"><title>${MES[i]}: ${v>0?'+':''}${fmt(v,0)} mm</title></rect>`
      +`<text x="${(L+(i+.5)*bw).toFixed(1)}" y="${(v<0?y(v)+12:y(v)-4).toFixed(1)}" text-anchor="middle" style="fill:var(--fg)">${v>0?'+':''}${fmt0(v)}</text><text x="${(L+(i+.5)*bw).toFixed(1)}" y="${Hd-6}" text-anchor="middle">${MZ[i]}</text>`;});
    $('jb-mes').innerHTML=o+`<text x="${L}" y="${T-3}">mm za měsíc</text>`; }
  // kapitola 3
  const mx35=Math.max(0,...bT.filter(b=>b.d35!=null).map(b=>b.d35)), c2=p2.cur;
  $('jb-ch3').innerHTML=`Tropických dní (aspoň 30 °C) bylo v letech 2001-2010 v průměru ${fmt0(d30a)} za rok, v letech ${ROK-10}-${ROK-1} v průměru <b>${fmt0(d30b)}</b>. Průměrná teplota se za roky ${obdT} mění o ${sgn(trT)} °C za deset let.`
    +(c2&&c2.d35!=null&&bT.some(b=>b.d35!=null)?` Letos (předběžně) bylo ${c2.d30} tropických dní, z toho ${c2.d35} s teplotou aspoň 35 °C; v letech ${obdT} jich bylo v jednom roce nejvýš ${mx35}.`:'');
  // kapitola 4: cetnost velkych dennich uhrnu po tretinach rady (jen roky se zmerenym dennim maximem)
  { const PM=Object.entries(R).filter(([r,z])=>z.Pmx!=null).map(([r,z])=>[+r,z.Pmx]), tri=[[1921,1955],[1956,1990],[1991,2025]].map(([a,b])=>{const q=PM.filter(x=>x[0]>=a&&x[0]<=b); return `${a}-${b} v ${q.filter(x=>x[1]>=40).length} z ${q.length} změřených let`;});
    $('jb-ch4').textContent = PM.length ? 'V koryčanské řadě velkých lijáků zatím nepřibývá ani neubývá.' : ''; JB.lijakTri = PM.length ? ` Den s úhrnem aspoň 40 mm přišel ${tri.join(', ')}.` : ''; }
  // kapitola 4: nejvetsi denni srazky (jen mereni Korycany)
  const top=(N.top_denni||[]).slice(0,5);
  if(top.length){ const mxP=top[0][1];
    $('jb-lijak').innerHTML=top.map(([d,v])=>`<div class="jb-bar"><span>${csd(d)}</span><span class="b"><i style="width:${(100*v/mxP).toFixed(0)}%"></i></span><span class="num">${fmt0(v)} mm</span></div>`).join('');
    $('jb-lijak-n').textContent=`Pro srovnání: běžný déšť má 10 mm a přichází asi ${fmt0(cetnost(10)||17)}x za rok.`;
    $('jb-lijak-z').innerHTML=`Měření ČHMÚ Koryčany ✅, jen dny skutečně změřené na stanici (roky doplněné z okolních stanic se nepočítají).`+(JB.lijakTri||'')+` Častější extrémní srážky jsou zatím jen výhled z klimatických modelů (viz Co nás čeká), v místním měření vidět nejsou.`;
  } else { $('jb-lijak').innerHTML=''; $('jb-lijak-n').textContent='Seznam se doplní po příštím přepočtu dlouhých řad.'; $('jb-lijak-z').textContent=''; }
  // kapitola 5: letosek
  const c1=p1.cur, dt=x=>x.slice(8,10).replace(/^0/,'')+'. '+x.slice(5,7).replace(/^0/,'')+'.';
  const lx=bT.filter(b=>b.lx!=null), mxL=lx.length?Math.max(...lx.map(b=>b.lx)):null, mxD=Math.max(...bT.map(b=>b.d30)), mxDr=bT.find(b=>b.d30===mxD);
  const lc=(c,a,b)=>`<div class="jb-card" style="border-top-color:var(${c})"><div class="big num">${a}</div><div class="cmp">${b}</div></div>`;
  if(c1||c2){ $('jb-letos-h').textContent=`6. Letošek do ${dt((c1||c2).do)}`;
    $('jb-letos').innerHTML=(c1?lc('--dry',`${fmt0(c1.P)} mm`,`srážek, ${fmt0(100*c1.P/c1.Pn)} % normálu za stejné období`):'')
      +(c2?lc('--soil',`${fmt0(c2.b)} mm`,`srážky minus výpar${c2.b<nejh.b?`, nejhůř od roku ${bV[0].r}`:''}`):'')
      +(c2?lc('--bad',`${c2.d30}`,`tropických dní, ${c2.d30>mxD?'nejvíc od roku '+bT[0].r:`rekord je ${mxD} (${mxDr.r})`}`):'')
      +(c2&&c2.lx!=null&&mxL!=null?lc('--hot',`${fmt(c2.lx,1)} °C`,`průměr letních maxim${c2.lx>mxL?`, nejteplejší léto od roku ${bT[0].r}`:`, rekord ${fmt(mxL,1)} °C`}`):''); }
  // 6: vyzva
  $('jb-l-call').innerHTML=`<div class="jb-cta-t"><h3>7. Co s tím u vás doma</h3><p>Vodu, která spadne na střechu a dvůr, jde udržet tam, kde spadla: sud pod okapem, dešťový záhon, strom, propustná dlažba. Spočítej si, kolik to dělá na tvém pozemku.</p><div class="mot-a"><a href="#" data-go="pozemek">Spočítej svůj pozemek →</a><a href="#" data-go="katalog">Katalog opatření →</a></div></div>`
    +`<svg class="il" viewBox="0 0 520 260" role="img" aria-label="Ilustrace: dům se sudem pod okapem, dešťovým záhonem, stromem a propustnou dlažbou"><rect class="soilbg" x="0" y="200" width="520" height="60"/><path class="soil" d="M0 200H520" stroke-width="2"/><path class="house" d="M60 200v-80h110v80" stroke-width="2.5"/><path class="ln" d="M46 122l69-52 69 52" fill="none" stroke-width="2.5"/><rect class="door ln" x="96" y="150" width="28" height="50" stroke-width="2"/><path class="ln" d="M184 122h8v40" fill="none" stroke-width="2.5"/><rect class="house" x="182" y="162" width="30" height="38" rx="4" stroke-width="2.5"/><rect class="wf2" x="185" y="176" width="24" height="21"/><path class="wfill soil" d="M236 200q30 22 60 0" stroke-width="2"/><g class="plant" stroke-width="2.5" stroke-linecap="round" fill="none"><path d="M252 202v-22M252 188q-6 0-8-8M252 186q6 0 8-8M280 202v-18M280 190q5 0 7-7"/></g><circle class="tree" cx="380" cy="104" r="44"/><path class="trunk" d="M380 148v52" stroke-width="5"/><g class="door ln" stroke-width="1.5"><rect x="440" y="206" width="22" height="10"/><rect x="466" y="206" width="22" height="10"/><rect x="492" y="206" width="22" height="10"/></g><g class="plant" stroke-width="2"><path d="M464 206v10M490 206v10"/></g><g class="num-b"><circle cx="197" cy="148" r="12"/><circle cx="266" cy="234" r="12"/><circle cx="380" cy="46" r="12"/><circle cx="477" cy="238" r="12"/></g><g class="num-t" text-anchor="middle"><text x="197" y="153">1</text><text x="266" y="239">2</text><text x="380" y="51">3</text><text x="477" y="243">4</text></g></svg>`;
  $('jb-l-call').querySelectorAll('[data-go]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault(); document.querySelector(`nav.tabs button[data-tab="${a.dataset.go}"]`).click(); window.scrollTo({top:0,behavior:'smooth'});}));
})();

document.getElementById('tab-jakbylo').addEventListener('click',e=>{ const a=e.target.closest('[data-vice]'); if(!a) return; e.preventDefault(); const d=$('jb-vice'); d.open=true; d.scrollIntoView({behavior:'smooth',block:'start'}); });
// ---------- detail: obdobi
const sel=$('jb-obd'), inOd=$('jb-od'), inDo=$('jb-do');
const roky=[...new Set(DNY.map(d=>d.slice(0,4)))].sort().reverse();
const mesice=[...new Set(DNY.map(d=>d.slice(0,7)))].sort().reverse();
const SEZ=[['zima','12-01','02-28',-1],['jaro','03-01','05-31',0],['léto','06-01','08-31',0],['podzim','09-01','11-30',0]];
let opts=[['p30',`posledních 30 dní`],['p42',`posledních 6 týdnů`],['p90',`posledních 90 dní`],['ytd',`od začátku roku ${ROK}`]];
roky.forEach(r=>SEZ.forEach(([n,a,b,off])=>{const od=`${+r+off}-${a}`, do_=`${r}-${b}`; if(DNY.some(d=>d>=od&&d<=do_)) opts.push([`r:${od}:${do_}`,`${n} ${r}`]);}));
mesice.forEach(k=>opts.push([`m:${k}`,`${MES[+k.slice(5)-1]} ${k.slice(0,4)}`]));
roky.forEach(r=>opts.push([`y:${r}`,`rok ${r} (zatím)`]));
opts.push(['vl','vlastní od - do']);
sel.innerHTML=opts.map(([v,t])=>`<option value="${v}">${t}</option>`).join(''); sel.value='p90';
inOd.min=inDo.min=DNY[0]; inOd.max=inDo.max=LAST;
function rozsah(){const v=sel.value; if(v==='vl') return [inOd.value||DNY[0],inDo.value||LAST];
  if(v[0]==='p') return [addD(LAST,1-parseInt(v.slice(1))),LAST]; if(v==='ytd') return [ROK+'-01-01',LAST];
  if(v.startsWith('m:')) {const k=v.slice(2); return [k+'-01',k+'-'+dim(+k.slice(0,4),+k.slice(5))];}
  if(v.startsWith('y:')) return [v.slice(2)+'-01-01',v.slice(2)+'-12-31'];
  const [,a,b]=v.split(':'); return [a,b];}
function stat(od,do_){
  const dd=DNY.filter(d=>d>=od&&d<=do_); const r={dd,dni:dd.length,P:0,nP:0,E:0,nE:0,Ts:0,nT:0,tmax:null,tmin:null,pmax:null,d1:0,d30:0,d35:0,tn:0,Txs:0,nTx:0,d0:0,suchoMax:0,zdr:{},nP_:0,nE_:0,nT_:0,posl:null};
  let sucho=0;
  dd.forEach(d=>{const [P,z,T,Tn,Tx,E]=W.dny[d]; const m=+d.slice(5,7), y=+d.slice(0,4), n=N.mesic[m];
    if(P!=null){r.P+=P;r.nP++;r.nP_+=n.P/dim(y,m);r.zdr[z]=(r.zdr[z]||0)+1; if(P>=1){r.d1++;r.posl=d;} if(!r.pmax||P>r.pmax[0])r.pmax=[P,d]; if(P<0.1){sucho++; if(sucho>r.suchoMax)r.suchoMax=sucho;} else sucho=0;}
    if(E!=null){r.E+=E;r.nE++;r.nE_+=n.ET0/dim(y,m);}
    if(T!=null){r.Ts+=T;r.nT++;r.nT_+=n.T;}
    if(Tx!=null){ if(!r.tmax||Tx>r.tmax[0])r.tmax=[Tx,d]; if(Tx>=30)r.d30++; if(Tx>=35)r.d35++; r.Txs+=Tx; r.nTx++; }
    if(Tn!=null){ if(!r.tmin||Tn<r.tmin[0])r.tmin=[Tn,d]; if(Tn<0)r.d0++; if(Tn>=20)r.tn++; }
  });
  r.T=r.nT?r.Ts/r.nT:null; r.Tn=r.nT?r.nT_/r.nT:null; r.bil=r.P-r.E; r.biln=r.nP_-r.nE_;
  return r;
}
function karta(cls,nazev,hod,jedn,cmp,src){return `<div class="jb-card ${cls}"><div class="eyebrow">${nazev}</div><div class="big num">${hod}<small style="font-size:.9rem;font-weight:400"> ${jedn}</small></div><div class="cmp ${cmp.k}">${cmp.t}</div><div class="src">${src}</div></div>`;}
function pct(a,b){return b?Math.round(100*a/b):null;}
function render(){
  const [od,do_]=rozsah(); const s=stat(od,do_); const vl=sel.value==='vl'; inOd.parentElement.style.display=inDo.parentElement.style.display=vl?'':'none';
  if(!vl){inOd.value=od;inDo.value=Math.min(do_,LAST)===do_?do_:LAST;}
  if(!s.dni){$('jb-cards').innerHTML='<p class="note">Pro toto období nejsou denní data.</p>';$('jb-graf').innerHTML='';$('jb-ext').innerHTML='';$('jb-roc').innerHTML='';$('jb-rank').innerHTML='';$('jb-roc-n').textContent='';return;}
  const pP=pct(s.P,s.nP_), pE=pct(s.E,s.nE_);
  const zd=Object.entries(s.zdr).map(([z,n])=>`${ZDR[z]||z} ${n} d`).join(', ');
  const obd=`${csd(s.dd[0])} - ${csd(s.dd[s.dd.length-1])}, ${dni(s.dni)}`;
  $('jb-cards').innerHTML=
    karta('p','Srážky',fmt(s.P,0),'mm',{k:pP>=100?'plus':'minus',t:`<b>${pP}&nbsp;%</b> normálu (${fmt(s.nP_,0)} mm za stejné dny, 1991-2020)`},`${obd}; ${zd}; ${dni(s.d1)} s deštěm ≥ 1 mm${s.posl?', naposledy '+csd(s.posl):''}`)+
    karta('t','Teplota',s.T==null?'-':fmt(s.T,1),'°C',{k:s.T>=s.Tn?'minus':'plus',t:`<b>${s.T>=s.Tn?'+':''}${fmt(s.T-s.Tn,1)}&nbsp;°C</b> proti průměru ${fmt(s.Tn,1)} °C (2001-2025)`},`průměr dne i noci; průměr nejvyšších teplot dne ${s.nTx?fmt(s.Txs/s.nTx,1)+' °C':'-'}, nejvýš ${s.tmax?fmt(s.tmax[0],1)+' °C '+csd(s.tmax[1]):'-'}; ČHMÚ Nemochovice, 8 km`)+
    karta('e','Možný výpar',fmt(s.E,0),'mm',{k:pE<=100?'plus':'minus',t:`<b>${pE}&nbsp;%</b> průměru (${fmt(s.nE_,0)} mm, 2001-2025)`},`z teploty, vlhkosti, větru a slunečního svitu (ČHMÚ, Penman-Monteith 📄)`)+
    karta('b','Srážky minus výpar',(s.bil>0?'+':'')+fmt(s.bil,0),'mm',{k:s.bil>=s.biln?'plus':'minus',t:`průměr ${s.biln>0?'+':''}${fmt(s.biln,0)} mm; ${s.bil<0?'krajině chybí':'voda zbývá'} <b>${fmt(Math.abs(s.bil),0)} mm</b>`},`kolik chybí nebo zbývá; není to odtok`);
  $('jb-ext').innerHTML=[
    ['Nejvíc za den',s.pmax?`<span class="num">${fmt(s.pmax[0],1)} mm</span> ${csd(s.pmax[1])}`:'-'],
    ['Nejdelší období bez deště',`<span class="num">${s.suchoMax}</span> ${s.suchoMax===1?'den':s.suchoMax<5?'dny':'dní'}`],
    ['Nejtepleji',s.tmax?`<span class="num">${fmt(s.tmax[0],1)} °C</span> ${csd(s.tmax[1])}`:'-'],
    ['Nejchladněji',s.tmin?`<span class="num">${fmt(s.tmin[0],1)} °C</span> ${csd(s.tmin[1])}`:'-'],
    ['Tropické dny (≥ 30 °C)',`<span class="num">${s.d30}</span>`],
    ['Supertropické dny (≥ 35 °C)',`<span class="num">${s.d35}</span>`],
    ['Tropické noci (min ≥ 20 °C)',`<span class="num">${s.tn}</span>`],
    ['Mrazové dny (min < 0 °C)',`<span class="num">${s.d0}</span>`],
  ].map(([a,b])=>`<div><span>${a}</span><span>${b}</span></div>`).join('');
  grafDenni(s.dd); rocniky(od,do_,s);
  $('jb-src').innerHTML=`Zdroje: ${W.stanice.chmu_korycany.nazev} (${W.stanice.chmu_korycany.typ}, ${W.stanice.chmu_korycany.km} km) a ${W.stanice.chmu_nemochovice.nazev} (${W.stanice.chmu_nemochovice.typ}, ${W.stanice.chmu_nemochovice.km} km, +22 m): ČHMÚ otevřená data, <a href="https://opendata.chmi.cz/" target="_blank" rel="noopener">opendata.chmi.cz</a> ✅, letošek = předběžná data (po kontrole ČHMÚ se mohou změnit; srážky Koryčany chodí se zpožděním, do té doby KS Koryčany Povodí Moravy nebo Nemochovice - zdroj je u karty). Normály: srážky Koryčany 1991-2020 (${N.rok.P} mm/rok), teplota a ET₀ Nemochovice 2001-2025 (stanice měří od 12/2000, 30letý normál nemá). ET₀ Penman-Monteith FAO-56 rov. 6 📄 (vlhkost a vítr Nemochovice, sluneční svit Staré Město / Kroměříž / Holešov). Skripty tools/12_pocasi.py, tools/13_normaly_pocasi.py; trend = lineární regrese přes roky 2001-2025.`;
}
function grafDenni(dd){
  const svg=$('jb-graf'); const Wd=720,Hd=230,L=34,R_=34,T=12,B=26; const w=Wd-L-R_,h=Hd-T-B;
  const sP=nice(0,Math.max(10,...dd.map(d=>W.dny[d][0]||0),...dd.map(d=>W.dny[d][5]||0)),4);
  const Ts=dd.flatMap(d=>[W.dny[d][2],W.dny[d][4]]).filter(x=>x!=null);
  const sT=nice(Math.min(0,...Ts),Math.max(30,...Ts),4);
  const x=i=>L+w*(i+.5)/dd.length, yP=v=>T+h-h*v/sP.hi, yT=v=>T+h-h*(v-sT.lo)/(sT.hi-sT.lo), bw=Math.max(1,w/dd.length-1);
  let o=osy(L,w,T,h,sP)+osy(L,w,T,h,sT,{right:true,suf:'°'});
  // prahy horka (ČHMÚ): čára s popiskem přímo v grafu, aby nesplynula s mřížkou; 35 °C jen když se v období vyskytlo
  const thr=[[30,'','30 °C tropický den']].concat(Math.max(...Ts)>=34?[[35,'s','35 °C supertropický den']]:[]);
  thr.forEach(([t,cls,lab])=>{o+=`<line class="thr ${cls}" x1="${L}" x2="${L+w}" y1="${yT(t)}" y2="${yT(t)}"><title>${lab}</title></line>`;});
  dd.forEach((d,i)=>{const [P,z,Tm,,Tx,E]=W.dny[d]; if(P!=null) o+=`<rect class="${z==='K'?'bP':'bPn'}" x="${x(i)-bw/2}" y="${yP(P)}" width="${bw}" height="${T+h-yP(P)}"><title>${csd(d)}: ${fmt(P,1)} mm (${ZDR[z]||'?'})${Tm!=null?', průměr '+fmt(Tm,1)+' °C':''}${Tx!=null?', nejvýš '+fmt(Tx,1)+' °C':''}${E!=null?', možný výpar '+fmt(E,1)+' mm':''}</title></rect>`;});
  const path=(idx,fy)=>{let p='',on=false;dd.forEach((d,i)=>{const v=W.dny[d][idx]; if(v==null){on=false;return;} p+=(on?'L':'M')+x(i).toFixed(1)+' '+fy(v).toFixed(1)+' '; on=true;}); return p;};
  o+=`<path class="lE" d="${path(5,yP)}"/><path class="lT" d="${path(2,yT)}"/><path class="lX" d="${path(4,yT)}"/>`;
  // dny nad prahem: bod na čáře nejvyšší teploty (tropický kruh, supertropický kosočtverec)
  dd.forEach((d,i)=>{const Tx=W.dny[d][4]; if(Tx==null||Tx<30) return; const cx=x(i), cy=yT(Tx), r=dd.length>120?2.2:3;
    o+= Tx>=35 ? `<path d="M${cx} ${cy-r-1.5}L${cx+r+1.5} ${cy}L${cx} ${cy+r+1.5}L${cx-r-1.5} ${cy}Z" style="fill:var(--hot)"><title>${csd(d)}: ${fmt(Tx,1)} °C, supertropický den</title></path>`
               : `<circle cx="${cx}" cy="${cy}" r="${r}" style="fill:var(--bad)"><title>${csd(d)}: ${fmt(Tx,1)} °C, tropický den</title></circle>`;});
  const krok=dd.length>40?Math.ceil(dd.length/12):dd.length>12?5:1;
  dd.forEach((d,i)=>{if(i%krok===0) o+=`<text x="${x(i)}" y="${Hd-8}" text-anchor="middle">${dd.length>40?(+d.slice(8))+'.'+(+d.slice(5,7))+'.':+d.slice(8)}</text>`;});
  thr.forEach(([t,cls,lab])=>{o+=`<text class="thr-t ${cls}" x="${L+w-4}" y="${yT(t)-3}" text-anchor="end">${lab}</text>`;});   // popisky až nad daty
  o+=`<text x="${L}" y="${T-3}">mm</text><text x="${L+w}" y="${T-3}" text-anchor="end">°C</text>`;
  svg.innerHTML=o;
}
function rocniky(od,do_,s){
  // porovnava se soucet celych kalendarnich mesicu uvnitr obdobi se stejnymi mesici v minulosti (jedine poctive srovnani pri mesicnich historickych datech)
  const mm=[]; for(let d=od.slice(0,7);d<=do_.slice(0,7);){const y=+d.slice(0,4),m=+d.slice(5); const a=d+'-01',b=d+'-'+dim(y,m); if(a>=od&&b<=do_&&DNY.filter(x=>x>=a&&x<=b).length>=dim(y,m)) mm.push([y,m]); d=m===12?`${y+1}-01`:`${y}-${String(m+1).padStart(2,'0')}`;}
  if(!mm.length){ $('jb-roc').innerHTML=''; $('jb-roc-h').textContent='Srovnání ročníků'; $('jb-roc-n').textContent='Období neobsahuje žádný uzavřený celý měsíc, srovnání s minulými roky tu nejde udělat (historická data ČHMÚ jsou po měsících). Pro srovnání vyber delší období, např. posledních 90 dní, od začátku roku nebo celý měsíc.'; $('jb-rank').innerHTML=''; return; }
  const rokRef=mm[mm.length-1][0], ofs=mm.map(([y,m])=>[y-rokRef,m]);
  const body=[]; Object.keys(R).map(Number).forEach(r=>{ if(r===rokRef) return; const vs=ofs.map(([o,m])=>R[r+o]?R[r+o].Pm[m-1]:null); if(vs.every(v=>v!=null)) body.push([r,vs.reduce((a,b)=>a+b,0)]);});
  const letos=mm.map(([y,m])=>stat(`${y}-${String(m).padStart(2,'0')}-01`,`${y}-${String(m).padStart(2,'0')}-${dim(y,m)}`).P).reduce((a,b)=>a+b,0);
  body.push([rokRef,letos]); body.sort((a,b)=>a[0]-b[0]);
  const norm=mm.reduce((a,[y,m])=>a+N.mesic[m].P,0);
  const nazev=mm.length===1?`${MES[mm[0][1]-1]}`:`${MES[mm[0][1]-1]} až ${MES[mm[mm.length-1][1]-1]}`;
  const svg=$('jb-roc'); const Wd=720,Hd=200,L=34,Rr=6,T=12,B=24,w=Wd-L-Rr,h=Hd-T-B; const sc=nice(0,Math.max(norm*1.2,...body.map(b=>b[1])),4), vmax=sc.hi;
  // osa x po letech: chybějící rok = mezera, ostatní se neposouvají
  const R0=body[0][0], bw=w/(rokRef-R0+1), X=r=>L+(r-R0)*bw, y=v=>T+h-h*v/vmax; let o=osy(L,w,T,h,sc)+`<text x="${L}" y="${T-3}">mm</text>`;
  body.forEach(([r,v])=>{const cls=r===rokRef?'now':v<norm*0.6?'lo':v>norm*1.4?'hi':''; const dm=r===rokRef?0:DOPL_M(ofs.map(([q,m])=>[r+q,m])); if(dm>=DOPL_MIN) o+=DMK(X(r)+bw/2,T+h+4); o+=`<rect class="rY ${cls}" x="${X(r).toFixed(1)}" y="${y(v)}" width="${Math.max(1,bw-1).toFixed(1)}" height="${T+h-y(v)}"><title>${r}: ${fmt(v,0)} mm (${fmt(100*v/norm,0)} % normálu)${r===rokRef?', předběžně':dm?`; v těchto měsících doplněno ${dm} ${dm===1?'den':dm<5?'dny':'dní'} z okolní stanice`:''}</title></rect>`; if((r%10===0&&r<rokRef-5)||r===rokRef) o+=`<text x="${X(r)+bw/2}" y="${Hd-8}" text-anchor="middle">${r}</text>`;});
  o+=`<line class="nrm" x1="${L}" x2="${L+w}" y1="${y(norm)}" y2="${y(norm)}"/><text x="${L+w}" y="${y(norm)-3}" text-anchor="end">normál ${fmt(norm,0)} mm</text>`;
  svg.innerHTML=o;
  $('jb-roc-h').textContent=`Srovnání ročníků: srážky ${nazev}`;
  $('jb-roc-n').textContent=`Uzavřené měsíce v období (${nazev} ${rokRef}) proti stejným měsícům v letech ${body[0][0]}-${body[body.length-2][0]}. Měsíční úhrny z denních dat ČHMÚ Koryčany (dny bez měření doplněné z okolních stanic, tečka pod rokem), letošek předběžně (dny bez stanice Koryčany z KS Koryčany a Nemochovic).`;
  const sorted=[...body].sort((a,b)=>a[1]-b[1]); const i=sorted.findIndex(b=>b[0]===rokRef);
  let rank=`<b>${rokRef}: ${fmt(letos,0)} mm</b> je <b>${i+1}. nejsušší</b> z ${sorted.length} let. Nejsušší ${sorted[0][0]} (${fmt(sorted[0][1],0)} mm), nejvlhčí ${sorted[sorted.length-1][0]} (${fmt(sorted[sorted.length-1][1],0)} mm).`;
  if(mm.length===1){const rk=N.rekordy[mm[0][1]]; if(rk) rank+=` Rekordy měsíce: nejvíc za den ${fmt(rk.P_den_max[1],0)} mm (${csd(rk.P_den_max[0])}); teplota max ${fmt(rk.TMA_max[1],1)} °C (${csd(rk.TMA_max[0])}), min ${fmt(rk.TMI_min[1],1)} °C (${csd(rk.TMI_min[0])}) v řadě Nemochovic 2001-2025.`;}
  $('jb-rank').innerHTML=rank;
}
sel.addEventListener('change',render); inOd.addEventListener('change',render); inDo.addEventListener('change',render); render();
})();

// ---------- zvetseni grafu do okna (22. 10. 2026, uzivatel): tlacitko Zvetsit nebo klik na graf; v okne kopie aktualniho grafu + legenda
(function(){
  if(typeof HTMLDialogElement==='undefined') return;
  const dlg=document.createElement('dialog'); dlg.className='zoom'; dlg.setAttribute('aria-labelledby','zoom-t');
  dlg.innerHTML='<div class="zoom-h"><b id="zoom-t"></b><button type="button" class="zoom-x" aria-label="Zavřít">✕</button></div><div class="zoom-c"><p class="note zoom-n">Graf jde posouvat do stran, nebo otoč telefon na šířku.</p><div class="zoom-b" id="zoom-b"></div><div id="zoom-l"></div></div>';
  document.body.appendChild(dlg);
  const zav=()=>dlg.close();
  dlg.querySelector('.zoom-x').addEventListener('click',zav);
  dlg.addEventListener('click',e=>{ if(e.target===dlg) zav(); });
  const IKO='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>';
  function nadpis(wrap){ for(let el=wrap.previousElementSibling; el; el=el.previousElementSibling){ if(el.matches('h2,h3,h4')) return el.textContent.trim(); const h=el.querySelector&&el.querySelector('h3,h4'); if(h) return h.textContent.trim(); } return 'Graf'; }
  function otevri(svg){
    const wrap=svg.parentNode, c=svg.cloneNode(true); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));
    document.getElementById('zoom-t').textContent=nadpis(wrap);
    const b=document.getElementById('zoom-b'); b.innerHTML=''; b.appendChild(c);
    const leg=wrap.nextElementSibling, l=document.getElementById('zoom-l'); l.innerHTML='';
    if(leg && leg.classList.contains('legend')){ const lc=leg.cloneNode(true); lc.removeAttribute('id'); l.appendChild(lc); }
    dlg.showModal(); b.scrollLeft=b.scrollWidth;   // na telefonu zacit u nejnovejsich let
  }
  document.querySelectorAll('svg.jb-chart').forEach(svg=>{
    const wrap=document.createElement('div'); wrap.className='zoom-wrap'; svg.parentNode.insertBefore(wrap,svg); wrap.appendChild(svg);
    const btn=document.createElement('button'); btn.type='button'; btn.className='zoom-btn'; btn.innerHTML=IKO+'Zvětšit'; btn.setAttribute('aria-label','Zvětšit graf');
    wrap.appendChild(btn); btn.addEventListener('click',()=>otevri(svg)); svg.addEventListener('click',()=>otevri(svg));
  });
})();

// hacek pro automaticke testy (tools: headless kontrola); v aplikaci se nevola
window.TEST_HOOK = async ()=>{ for(let t=0;t<40 && !PARC.feats.length;t++) await new Promise(r=>setTimeout(r,100)); const p=PARC.feats.find(p=>p.f.properties.rd>0 && p.f.properties.plocha_m2>150); if(!p) return {hook:'bez parcel'}; let x=0,y=0; p.ring.forEach(([a,b])=>{x+=a;y+=b}); x/=p.ring.length; y/=p.ring.length; map.setView([y,x],18); map.fire('click',{latlng:L.latLng(y,x)}); await new Promise(r=>setTimeout(r,600)); return {hook:'ok', parc:p.f.properties.cislo}; };
// start
try{const t=localStorage.getItem('kor_tab'); if(t){document.querySelector(`nav.tabs button[data-tab="${t}"]`)?.click();}}catch(e){}
recalc();
pzObnov();
</script>
"""
def cesky_datum(iso):
    r, m, d = iso[:10].split("-")
    return f"{int(d)}. {int(m)}. {r}"
OPM = json.load(open(os.path.join(ROOT, "data", "opatreni.json"), encoding="utf-8"))["meta"]
_dny = sorted(data["pocasi"]["dny"]) if isinstance(data.get("pocasi"), dict) and isinstance(data["pocasi"].get("dny"), dict) else []
POCD = cesky_datum(_dny[-1]) if _dny else "?"
JADRO_JS = open(os.path.join(ROOT, "web", "jadro.js"), encoding="utf-8").read()
html = (HTML.replace("__LEAFLET_CSS__", LEAFLET_CSS).replace("__LEAFLET_JS__", LEAFLET_JS + "\n" + JADRO_JS).replace("__DATA__", DATA_JS)
        .replace("__KATV__", OPM["verze"]).replace("__KATD__", cesky_datum(OPM["datum"])).replace("__POCD__", POCD)
        .replace("__POPIS__", "Osvětová aplikace skautů a ZŠ Koryčany: jak u nás prší a vysychá, kolik vody odteče z tvého pozemku a co se dá udělat. Zjednodušený model, nevalidováno.")
        .replace("__RD__", str(data["uzemi"]["rd_pocet"])).replace("__ROOF__", str(round(data["uzemi"]["rd_strechy_m2"] / data["uzemi"]["rd_pocet"]))))
pre = '<!doctype html>\n<html lang="cs">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
i = html.index('<header class="top">')
FOTO_ALT = {}
def _foto(m):
    jm, alt, lazy = m.group(1), m.group(2), m.group(3) != "eager"
    velka = os.path.exists(os.path.join(ROOT, "web", "foto", f"{jm}-2400.webp"))
    srcset = f' srcset="web/foto/{jm}-1200.webp 1200w, web/foto/{jm}-2400.webp 2400w" sizes="(min-width:1232px) 1168px, 100vw"' if velka else ""
    return (f'<figure class="foto-pas"><img src="web/foto/{jm}-1200.webp"{srcset} width="1200" height="300" alt="{alt}"'
            + (' loading="lazy"' if lazy else ' fetchpriority="high"') + ' decoding="async"></figure>')
html = re.sub(r'<!--FOTO:([a-z0-9-]+)\|([^|\n]*?)(?:\|(eager))?-->', _foto, html)
html = pre + html[:i] + '</head>\n<body>\n' + html[i:] + '\n</body>\n</html>\n'
for out in (os.path.join(ROOT, "prototyp", "index.html"), os.path.join(ROOT, "index.html")):
    h = html.replace('web/foto/', '../web/foto/') if os.sep + "prototyp" + os.sep in out else html
    open(out, "w", encoding="utf-8").write(h)
print("ok", len(html)//1024, "KB ->", "prototyp/index.html, index.html")
