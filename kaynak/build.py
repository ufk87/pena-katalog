# -*- coding: utf-8 -*-
"""PENA katalog üreticisi.  Kullanım:  python kaynak/build.py
Çıktılar PENA_Katalog/ klasörüne yazılır. Veriyi değiştirmek için pena_data.py düzenlenir."""
import base64, csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pena_data import *  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "gorseller")
FAMN = {f["key"]: f["name"] for f in FAMILIES}

LEVELS = [
 ("Ürün ailesi kodu", "PN-[AİLE]", "PN-BR", "6 aile; yeni aile yalnızca standart revizyonuyla açılır"),
 ("Ticari model kodu", "PN-[AİLE]-[MODEL]-[VARYANT]", "PN-BR-700-G", "MODEL: 3–4 hane (nominal sınıf/sıra), VARYANT: G, B, BG …"),
 ("Satış konfigürasyonu", "[MODEL KODU]/[OPS].[OPS]", "PN-BR-700-G/DS.RF", "Opsiyonlar alfabetik sırada, nokta ile ayrılır"),
 ("Opsiyon kodu", "2 harf", "RF, DS, DR, TW, SS, AT, RV, IO", "Yalnızca teknik olarak uyumlu modellerde sunulur"),
 ("Alt montaj numarası", "PNA-[MODÜL]-[NNNN]", "PNA-HD-0001", "Modül sınıfı (HD, GT, BR…) + sıra no; ürün kodundan bağımsız"),
 ("İmalat parçası numarası", "PNP-[KAT]-[NNNNNN]", "PNP-SM-000123", "Kategori + anlamsız sıra no"),
 ("Satın alınan komponent", "PNC-[KAT]-[NNNNNN]", "PNC-PU-000045", "Üretici parça no ayrı alanda tutulur"),
 ("Teknik revizyon", "R[NN] (ürün/modül) · A, B, C (parça)", "PN-GT-100 – R01", "Revizyon ticari kodu değiştirmez; form-fit-function değişirse yeni parça no"),
 ("Makine seri numarası", "YYYY-NNNN", "2027-0001", "Her fiziksel makine; BOM revizyonu, kritik komponent ve test kayıtlarına bağlanır"),
]
COMP = [("PU", "Pompa"), ("SN", "Sensör"), ("VL", "Valf, filtre, çekvalf"), ("MT", "Motor / motor-redüktör"), ("EL", "Elektrik-elektronik (kart, PLC, LED, kontaktör)"),
        ("PS", "Güç kaynağı"), ("CN", "Konnektör"), ("HS", "Hortum, rakor, drenaj bağlantısı"), ("BG", "Bağlantı elemanı, ayak"), ("FR", "Fırça"),
        ("RL", "Rulman / yatak"), ("TR", "Turnike mekanizması"), ("CK", "Kimyasal dozaj ekipmanı"), ("NZ", "Nozül"), ("TK", "Tank / bidon")]
PART = [("SM", "Sac metal (lazer, büküm)"), ("TM", "Talaşlı imalat"), ("KN", "Kaynaklı konstrüksiyon"), ("TB", "Boru / profil büküm"), ("PL", "Plastik imalat parça")]
SW = [("Montaj (modül)", "PNA-HD-0001.SLDASM"), ("Ürün üst montajı", "PN-BR-700-G.SLDASM"), ("Sac metal parça", "PNP-SM-000123.SLDPRT"),
      ("Talaşlı parça", "PNP-TM-000202.SLDPRT"), ("Satın alınan komponent", "PNC-MT-000204.SLDPRT / .STEP"), ("Teknik resim", "PNP-SM-000123.SLDDRW"),
      ("Yayınlanan resim (revizyonlu)", "PNP-SM-000123_RevB.pdf / .DXF"), ("Revizyon kaydı", "SolidWorks özel özellikleri + ECN-2027-001")]
INTL = {
 "iec": "IEC 81346, endüstriyel sistemlerde nesneleri fonksiyon (=), ürün (-) ve yer (+) bakış açılarıyla tanımlayan referans tanımlama sistemidir. PENA modül sınıfları (HD-ASM, GT-ASM…) ürün bakış açısındaki ana bileşenlere karşılık gelir; elektrik şemalarında ve makine üzerindeki etiketlerde IEC 81346 tarzı tanımlar kullanılabilir (ör. =GT1-M1 turnike tahrik motoru, +PNL1 pano). Bu tanımlar 'makinedeki konumu/işlevi' anlatır; PNA/PNP/PNC parça numaralarının yerine geçmez, onlarla eşleştirilir.",
 "gs1": "GTIN, GS1 tarafından ticari ürünlere verilen küresel ürün numarasıdır (GS1 Türkiye üyeliği ve firma ön eki gerekir). Önerilen ilişki: her satış konfigürasyonuna (örn. PN-BR-700-G/DS.RF) gerektiğinde bir GTIN atanır; teknik revizyon GTIN'i değiştirmez. Seri numarası, GS1 Dijital Bağlantı / SGTIN ile QR etikette GTIN + seri no olarak taşınabilir. PENA iç kodları GTIN'in yerine geçmez; GTIN yalnızca dış ticaret ve dağıtım kanalları için gereklidir.",
}

def b64(path):
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

def state(embed=True):
    models = []
    for m in MODELS:
        d = json.loads(json.dumps(m))
        p = os.path.join(IMG, d["ref"]["file"])
        if embed and os.path.exists(p):
            d["ref"]["img"] = b64(p)
        elif not os.path.exists(p):
            d["ref"]["verify"] = "Fotoğraf yok"
        models.append(d)
    return {
        "buildId": "2026-11-29-r03", "doc": DOC, "families": FAMILIES, "modules": MODULES, "options": OPTIONS,
        "stages": STAGES, "models": models, "dev": DEV, "months": MONTHS,
        "plan": [dict(id=p[0], product=p[1], task=p[2], owner=p[3], start=p[4], end=p[5], pre=p[6], out=p[7], dec=p[8], risk=p[9], m0=p[10], m1=p[11]) for p in PLAN],
        "bom": [dict(level=b[0], no=b[1], desc=b[2], type=b[3], qty=b[4], unit=b[5], note=b[6]) for b in BOM],
        "suppliers": SUPPLIERS, "supplierSpec": SUPPLIER_SPEC, "levels": LEVELS, "compCats": COMP, "partCats": PART, "swNames": SW, "intl": INTL,
    }

def w_csv(name, header, rows):
    with open(os.path.join(ROOT, name), "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.writer(f, delimiter=";")
        wr.writerow(header); wr.writerows(rows)

def master_rows():
    rows = []
    for m in MODELS:
        r = m["ref"]
        rows.append([m["code"], FAMN[m["family"]], m["name"], m["desc"], " | ".join(m["std"]), ", ".join(m["options"]) or "—",
                     ", ".join(m["modules"]), r["maker"], r["model"], r["file"], r["url"] if r["url"].startswith("http") and "tanriver" not in r["url"] and "heimedt" not in r["url"] else f'{r["source"]} ({r["url"]})',
                     m["techStatus"], f'Konsept (öncelik {m["priority"]})' if m["priority"] else "Konsept",
                     (m["notes"] + " " if m["notes"] else "") + "Ölçüler: " + m["dims"] + ". Referans farkı: " + r["diff"]])
    return rows
MASTER_H = ["Ürün kodu", "Ürün ailesi", "Ticari ad", "Ürün açıklaması", "Standart donanımlar", "Opsiyonlar", "Ortak modüller",
            "Referans üretici", "Referans model", "Fotoğraf dosyası", "Fotoğraf bağlantısı", "Teknik durum", "Geliştirme aşaması", "Teknik notlar"]

def matrix():
    h = ["Ürün kodu", "Ticari ad"] + [x["code"] for x in MODULES] + ["Modül sayısı"]
    rows = [[m["code"], m["name"]] + ["X" if x["code"] in m["modules"] else "" for x in MODULES] + [len(m["modules"])] for m in MODELS]
    rows.append(["Kullanan model sayısı", ""] + [sum(x["code"] in m["modules"] for m in MODELS) for x in MODULES] + [""])
    return h, rows

def img_rows():
    return [[m["code"], m["ref"]["file"], m["ref"]["maker"], m["ref"]["model"], m["ref"]["source"], m["ref"]["url"], m["ref"]["verify"], m["ref"]["diff"]] for m in MODELS]
IMG_H = ["PENA model kodu", "Fotoğraf dosya adı", "Referans üretici", "Referans ürün", "Kaynak", "Orijinal kaynak bağlantısı", "Fotoğraf doğrulama durumu", "Fark / not"]
SUP_H = ["Komponent", "Modeller", "Firma", "Ürün", "Tip", "Kanal", "Fiyat (arama sonucu)", "Bağlantı", "Not", "Durum"]
def sup_rows():
    return [[x["component"], ", ".join(x["models"]), x["company"], x["product"], x["type"], x["channel"], x["price"], x["url"], x["note"], x["status"]] for x in SUPPLIERS]
BOM_H = ["Seviye", "Kalem no", "Tanım", "Tip (A/M/S)", "Miktar", "Birim", "Not"]
PLAN_H = ["No", "Ürün", "Görev", "Sorumlu (rol)", "Başlangıç", "Hedef bitiş", "Ön koşul", "Teslim edilecek çıktı", "Karar noktası", "Teknik risk"]

def xlsx():
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook(); first = True
    def sheet(title, header, rows, widths=None):
        nonlocal first
        ws = wb.active if first else wb.create_sheet(); first = False
        ws.title = title; ws.append(header)
        for r in rows: ws.append(list(r))
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="7A1426")
            c.alignment = Alignment(wrap_text=True, vertical="top")
        for row in ws.iter_rows(min_row=2):
            for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes = "B2"; ws.auto_filter.ref = ws.dimensions
        for i, wdt in enumerate(widths or [18] * len(header)):
            ws.column_dimensions[ws.cell(1, i + 1).column_letter].width = wdt
    sheet("Urun_Ana_Veri", MASTER_H, master_rows(), [14, 16, 16, 34, 45, 12, 30, 22, 36, 20, 40, 13, 18, 60])
    h, r = matrix(); sheet("Modul_Matrisi", h, r, [16, 18] + [8] * len(MODULES) + [10])
    sheet("Moduller", ["Modül", "Ad", "Faz", "Teknoloji", "Açıklama", "Kullanan model sayısı", "Kullanan modeller"],
          [[x["code"], x["name"], x["phase"], x["tech"], x["desc"], sum(x["code"] in m["modules"] for m in MODELS), ", ".join(m["code"] for m in MODELS if x["code"] in m["modules"])] for x in MODULES], [10, 30, 6, 18, 60, 10, 60])
    sheet("BOM_PN-BR-700-G", BOM_H, BOM, [7, 18, 55, 9, 8, 7, 45])
    sheet("Gelistirme_Plani", PLAN_H, [p[:10] for p in PLAN], [6, 14, 50, 26, 12, 12, 18, 32, 24, 22])
    sheet("Gorsel_Referans", IMG_H, img_rows(), [14, 22, 26, 45, 40, 50, 30, 60])
    sheet("Teknik_Kartlar", ["Ürün kodu", "Çalışma prensibi", "Kullanım alanları", "Ana mekanik bileşenler", "Elektrik ve otomasyon", "Pompa ve dozaj", "Sensörler", "Malzeme", "Ölçüler", "Su ve drenaj", "Elektrik bağlantısı", "İmal edilecek parçalar", "Satın alınacak komponentler", "Montaj yöntemi", "Teknik riskler", "Test ihtiyaçları"],
          [[m["code"], m["principle"], m["applications"], " | ".join(m["mech"]), m["elec"], m["pump"], m["sensors"], m["material"], m["dims"], m["water"], m["power"], " | ".join(m["make"]), " | ".join(m["buy"]), m["assembly"], " | ".join(m["risks"]), " | ".join(m["tests"])] for m in MODELS], [14] + [32] * 15)
    sheet("Tedarikci_Adaylari", SUP_H, sup_rows(), [24, 14, 26, 40, 16, 30, 26, 50, 45, 16])
    sheet("Kodlama_Seviyeleri", ["Kimlik", "Yapı", "Örnek", "Not"], LEVELS, [26, 34, 30, 60])
    wb.save(os.path.join(ROOT, "PENA_Urun_Ana_Veri.xlsx"))

def md_standard():
    L = [f"# PENA-STD-001 – Ürün ve Malzeme Kodlama Standardı", "",
         f"**Revizyon:** 00 (taslak) · **Tarih:** {DOC['date']} · **Kapsam:** {DOC['company']} · **Bağlı doküman:** PENA-PRJ-001 Rev 02", "",
         "> Bu doküman şirket içi bir standarttır. ISO veya IEC tarafından sertifikalandırılmış bir standart değildir; IEC 81346 ve GS1 ile ilişkisi Bölüm 9'da açıklanmıştır.", "",
         "## 1. Amaç", "Ürün ailesi, ticari model, satış konfigürasyonu, opsiyon, alt montaj, imalat parçası, satın alınan komponent, teknik revizyon ve seri numarasını birbirinden ayrı, çakışmasız ve genişletilebilir şekilde tanımlamak.", "",
         "## 2. Temel kurallar",
         "1. Ticari model kodu ile parça/alt montaj numaraları **aynı sistemde karıştırılmaz** (PN- ürün, PNA-/PNP-/PNC- mühendislik).",
         "2. Parça numaraları **anlamsız sıra numarasıdır**; yalnızca kategori ön eki taşır. Tanım, malzeme, ölçü numaraya gömülmez.",
         "3. Teknik revizyon ticari model kodunu değiştirmez. Parçanın form-uyum-fonksiyonu (değiştirilebilirlik) bozulursa **yeni parça numarası** açılır, aksi halde revizyon artar.",
         "4. Bir kod bir kez kullanıldıktan sonra başka bir nesneye verilmez (iptal edilse bile).",
         "5. Standart donanım opsiyon kodu olarak gösterilmez; acil tahliye ve zorunlu güvenlik fonksiyonları ücretli opsiyon değildir.", "",
         "## 3. Kodlama seviyeleri", "", "| # | Kimlik | Yapı | Örnek | Not |", "|---|---|---|---|---|"]
    L += [f"| {i+1} | {a} | `{b}` | `{c}` | {d} |" for i, (a, b, c, d) in enumerate(LEVELS)]
    L += ["", "## 4. Ürün aileleri", "", "| Aile kodu | Ticari isim | Kapsam |", "|---|---|---|"] + [f"| `{f['code']}` | {f['name']} | {f['scope']} |" for f in FAMILIES]
    L += ["", "Yeni aile ancak mevcut ailelerden hiçbirine uymayan ürün için, bu standardın revizyonuyla açılır.", "",
          "## 5. Ticari model kodu", "", "`PN-[AİLE]-[MODEL]-[VARYANT]` → örnek `PN-BR-700-G`", "",
          "- **PN**: PENA Makine · **AİLE**: 2 harf · **MODEL**: 3–4 hane; BRUSH'ta nominal fırça uzunluğu sınıfı (700/1200), diğer ailelerde 10'ar/100'er artan sıra (boşluk bırakılır) · **VARYANT**: konfigürasyon harfi",
          "- Varyant harfleri: `G` turnikeli (Gate), `B` çizme yanı fırçalı (Boot), `BG` çizme + turnike. Yeni harf bu tabloya eklenmeden kullanılmaz.", "",
          "### 5.1 Portföy (23 model)", "", "| Kod | Ad | Açıklama | Modüller | Opsiyonlar |", "|---|---|---|---|---|"]
    L += [f"| `{m['code']}` | {m['name']} | {m['desc']} | {', '.join(m['modules'])} | {', '.join(m['options']) or '—'} |" for m in MODELS]
    L += ["", "Model kodlarında çakışma kontrolü: 23 kod benzersizdir (build.py otomatik kontrol eder).", "",
          "## 6. Satış konfigürasyonu ve opsiyonlar", "", "Konfigürasyon: `[MODEL]/[OPS1].[OPS2]` (opsiyonlar alfabetik). Örnek: `PN-BR-700-G/DS.RF`.", "",
          "| Opsiyon | Açıklama | Sunulduğu modeller |", "|---|---|---|"]
    L += [f"| `{o['code']}` | {o['name']} | {', '.join(m['code'] for m in MODELS if o['code'] in m['options']) or '— (yalnızca standart donanım olarak)'} |" for o in OPTIONS]
    L += ["", "Notlar: `RV` ayrı opsiyon olarak sunulmaz; çift yönlü geçiş GT-200'de standarttır. `AT` ST-200 ve ST-200-G'de standarttır, yalnızca LN-200'de opsiyondur. `SS` ve `TW` LN-100'de standarttır.", "",
          "## 7. Alt montaj, imalat parçası ve komponent numaraları", "",
          "### 7.1 Modül sınıfları (alt montaj ön eki)", "", "| Sınıf | Ad | Faz |", "|---|---|---|"] + [f"| `{x['code']}` | {x['name']} | {x['phase']} |" for x in MODULES]
    L += ["", "Benzersiz alt montaj numarası: `PNA-[sınıf 2 harf]-[4 hane]` → `PNA-HD-0001`. Aynı modülün farklı varyantları (örn. tek/çift el) ayrı PNA numarası alır.", "",
          "### 7.2 İmalat parçası `PNP-[KAT]-[6 hane]`", "", "| Kat | Açıklama |", "|---|---|"] + [f"| `{a}` | {b} |" for a, b in PART]
    L += ["", "### 7.3 Satın alınan komponent `PNC-[KAT]-[6 hane]`", "", "| Kat | Açıklama |", "|---|---|"] + [f"| `{a}` | {b} |" for a, b in COMP]
    L += ["", "Her PNC kaydında ayrıca: üretici, üretici parça no, onaylı tedarikçi(ler), muadil parça listesi tutulur.", "",
          "## 8. Revizyon ve seri numarası", "",
          "- Ürün/modül revizyonu: `R00` (tasarım taslağı), `R01` (ilk onaylı) … Örnek: `PN-GT-100 – R01`.",
          "- Parça revizyonu: `A, B, C…` (taslakta `-` veya `0`). Revizyon değişikliği bir Mühendislik Değişiklik Bildirimi (ECN-YYYY-NNN) ile yapılır.",
          "- Seri numarası: `YYYY-NNNN` (örn. `2027-0001`), yıl içinde sıralı, tüm aileler için ortak sayaç. Seri no kaydı: model + konfigürasyon + BOM revizyonu + kritik komponent seri/lot no (pompa, motor, kontrol kartı, turnike mekanizması) + test raporu no + üretim tarihi + müşteri.", "",
          "## 9. Uluslararası sistemlerle ilişki", "", f"**IEC 81346:** {INTL['iec']}", "", f"**GS1 / GTIN:** {INTL['gs1']}", "",
          "## 10. SolidWorks dosya yönetimi", "", "| Dosya türü | Ad kuralı |", "|---|---|"] + [f"| {a} | `{b}` |" for a, b in SW]
    L += ["", "Kurallar:", "- Dosya adı = parça numarası (revizyon dosya adına yazılmaz; `Revision` özel özelliğinde tutulur). Yalnızca yayınlanan PDF/DXF revizyon ekini taşır.",
          "- Zorunlu özel özellikler: `PartNo`, `Description`, `Material`, `Revision`, `Type (M/S/A)`, `Module`, `DrawnBy`, `Weight`.",
          "- Satın alınan komponent modelleri `PNC-...` adıyla ayrı kütüphane klasöründe tutulur; üretici CAD dosyası yeniden adlandırılarak kopyalanır (lisans koşulları korunur).",
          "- Klasör yapısı: `01_Moduller/HD-ASM/`, `02_Urunler/PN-BR-700-G/`, `03_Kutuphane/PNC/`, `04_Yayin/PDF-DXF/`, `05_ECN/`.",
          "- Mevcut dosyalar (`pena_hijyen_bariyeri_model_01/PENA01 LZ 001.SLDPRT`, `PENA01 MON 001.SLDASM`) bu standarda geçişte PNP-SM / PNA numaralarına eşleştirilmeli; eski ad `LegacyName` özelliğinde saklanmalıdır.",
          "- PDM yazılımı (örn. SOLIDWORKS PDM) kullanılmıyorsa numara havuzu `PENA_Urun_Ana_Veri.xlsx` içinde ayrı bir sayfada tek kişi tarafından yönetilmelidir.", ""]
    with open(os.path.join(ROOT, "PENA-STD-001_Kodlama_Standardi.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))

def md_plan():
    L = ["# PENA – İlk Beş Ürün Geliştirme Planı", "", f"**Doküman:** PENA-PRJ-001 eki · **Tarih:** {DOC['date']} · **Dönem:** Aralık 2026 – Kasım 2027", "",
         "> Sorumlular rol bazındadır; kişi ataması proje yöneticisi tarafından yapılır. Tarihler planlama hedefidir.", "",
         "## 1. Öncelik ve modül bağımlılığı", "", "| Öncelik | Model | Geliştirme hedefi | Modüller | Bağımlılık |", "|---|---|---|---|---|",
         "| 1 | PN-HD-020 | El dezenfeksiyon teknolojisi (HD-ASM) | HD, EL, FR | — |",
         "| 2 | PN-GT-100 | Turnike ve geçiş kontrol platformu (GT-ASM) | HD, GT, EL, FR | HD-ASM arayüzü (Şub 2027), HD-ASM R01 (Nis 2027) |",
         "| 3 | PN-BR-700 | Motorlu fırça + dozaj (BR-ASM, FL-ASM) | BR, FL, EL, FR | Bağımsız; HD ile paralel |",
         "| 4 | PN-BR-700-G | Modüllerin birleşimi | BR, HD, GT, FL, EL, FR | HD-ASM R01 + GT-ASM R01 + BR-ASM R01 (Tem 2027) |",
         "| 5 | PN-ST-200-G | Otomatik paspas modülü (ST-ASM) | ST, HD, GT, FL, EL, FR | GT-ASM R01; ST-ASM Faz 2 |", "",
         "## 2. Takvim", "", "| No | Ürün | Görev | Sorumlu | Başlangıç | Bitiş | Ön koşul | Çıktı | Karar noktası | Risk |", "|---|---|---|---|---|---|---|---|---|---|"]
    L += ["| " + " | ".join(str(x) for x in p[:10]) + " |" for p in PLAN]
    L += ["", "## 3. Ay bazında görünüm", "", "| Görev | " + " | ".join(MONTHS) + " |", "|---|" + "---|" * len(MONTHS)]
    L += [f"| {p[0]} {p[1]} | " + " | ".join("■" if p[10] <= i <= p[11] else "" for i in range(12)) + " |" for p in PLAN]
    L += ["", "## 4. Ürün bazında mevcut durum", ""]
    for c, d in DEV.items():
        L += [f"### {c}", f"- **Mevcut aşama:** {STAGES[d['stageIndex']]} (1/15)", f"- **Sonraki görev:** {d['next']}",
              f"- **Teknik eksikler:** {'; '.join(d['gaps'])}", f"- **Tedarik ihtiyaçları:** {'; '.join(d['supply'])}",
              f"- **Prototip:** {d['proto']} · **Test:** {d['test']}", f"- **Hedef:** {d['target']}", ""]
    L += ["## 5. Geliştirme aşamaları (her ürün için)", ""] + [f"{i+1}. {s}" for i, s in enumerate(STAGES)]
    L += ["", "## 6. Müşteri görüşmelerinin zamanlaması",
          "- Ara 2026 – Oca 2027: yalnızca 3–5 müşteriyle ihtiyaç doğrulama (satış ziyareti değil).",
          "- Şartname + SolidWorks tasarımı + render + ön maliyet + hedef fiyat + kısa tanıtım dokümanı hazır olduğunda (HD-020 için ≈ Mar 2027) kapsamlı görüşmeler.",
          "- Çalışan prototip hazır olduğunda pilot müşteri ziyaretleri (HD-020 ≈ May–Haz 2027).", "",
          "## 7. Uygunluk notu",
          "Makine Yönetmeliği (EU) 2023/1230, 20.01.2027'den itibaren 2006/42/EC'nin yerini alır. Ayrıca LVD 2014/35/EU, EMC 2014/30/EU ve ilgili uyumlaştırılmış standartlar (EN ISO 12100 risk değerlendirmesi, EN 60204-1 makine elektrik donanımı, EN ISO 13849-1 güvenlik fonksiyonları, gıda makineleri için EN 1672-2 hijyen gereklilikleri) değerlendirilmelidir. Turnikelerde acil tahliye ve kaçış yolu gereklilikleri bina/yangın mevzuatıyla birlikte ele alınmalıdır. Bu liste uzman tarafından doğrulanmalıdır.", "",
          "## 8. Yeni ürün geliştirme kuralı (her yeni model öncesi)",
          "1. Mevcut modüllerin hangileri kullanılabilir? 2. Yeni mekanizma gerçekten gerekli mi? 3. Kontrol sistemi yeniden kullanılabilir mi? 4. Mevcut pompa/sensör/elektrik komponentleri yeterli mi? 5. Ortak parça oranı nedir? 6. Müşteriye anlamlı avantaj var mı? 7. Ayrı ürün olarak tanımlanması gerekli mi?", ""]
    with open(os.path.join(ROOT, "PENA_Ilk_Bes_Urun_Gelistirme_Plani.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))

def checks():
    codes = [m["code"] for m in MODELS]
    assert len(codes) == 23, len(codes)
    assert len(set(codes)) == 23, "kod çakışması"
    assert len(FAMILIES) == 6
    mc = {x["code"] for x in MODULES}; oc = {o["code"] for o in OPTIONS}
    for m in MODELS:
        assert set(m["modules"]) <= mc, m["code"]; assert set(m["options"]) <= oc, m["code"]
        assert m["family"] in FAMN
    for c in DEV: assert c in codes
    for x in SUPPLIERS: assert set(x["models"]) <= set(codes), x["company"]
    bomnos = [b[1] for b in BOM]; assert len(bomnos) == len(set(bomnos)), "BOM kalem no tekrarı"
    print("Kontroller OK: 6 aile, 23 benzersiz model, modül/opsiyon referansları geçerli, BOM kalem no benzersiz")

if __name__ == "__main__":
    checks()
    S = state(True)
    tpl = open(os.path.join(os.path.dirname(__file__), "template.html"), encoding="utf-8").read()
    js = json.dumps(S, ensure_ascii=False).replace("</", "<\\/")
    out = tpl.replace("/*__DATA__*/", js)
    p = os.path.join(ROOT, "PENA_Urun_Gelistirme_Katalogu.html")
    open(p, "w", encoding="utf-8").write(out)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)  # GitHub Pages giriş sayfası
    print("HTML:", p, round(os.path.getsize(p) / 1048576, 2), "MB")
    w_csv("PENA_Urun_Ana_Veri.csv", MASTER_H, master_rows())
    h, r = matrix(); w_csv("PENA_Moduler_Urun_Agaci_Matrisi.csv", h, r)
    w_csv("PENA-BR-700-G_Ornek_Cok_Seviyeli_BOM.csv", BOM_H, BOM)
    w_csv("PENA_Gorsel_Referans_Listesi.csv", IMG_H, img_rows())
    w_csv("PENA_Tedarikci_Adaylari.csv", SUP_H, sup_rows())
    w_csv("PENA_Ilk_Bes_Urun_Takvim.csv", PLAN_H, [p[:10] for p in PLAN])
    xlsx(); md_standard(); md_plan()
    print("Tamam.")
