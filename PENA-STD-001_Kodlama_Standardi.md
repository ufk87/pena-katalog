# PENA-STD-001 – Ürün ve Malzeme Kodlama Standardı

**Revizyon:** 00 (taslak) · **Tarih:** 29.11.2026 · **Kapsam:** PENA Makine Sanayi ve Ticaret Limited Şirketi · **Bağlı doküman:** PENA-PRJ-001 Rev 02

> Bu doküman şirket içi bir standarttır. ISO veya IEC tarafından sertifikalandırılmış bir standart değildir; IEC 81346 ve GS1 ile ilişkisi Bölüm 9'da açıklanmıştır.

## 1. Amaç
Ürün ailesi, ticari model, satış konfigürasyonu, opsiyon, alt montaj, imalat parçası, satın alınan komponent, teknik revizyon ve seri numarasını birbirinden ayrı, çakışmasız ve genişletilebilir şekilde tanımlamak.

## 2. Temel kurallar
1. Ticari model kodu ile parça/alt montaj numaraları **aynı sistemde karıştırılmaz** (PN- ürün, PNA-/PNP-/PNC- mühendislik).
2. Parça numaraları **anlamsız sıra numarasıdır**; yalnızca kategori ön eki taşır. Tanım, malzeme, ölçü numaraya gömülmez.
3. Teknik revizyon ticari model kodunu değiştirmez. Parçanın form-uyum-fonksiyonu (değiştirilebilirlik) bozulursa **yeni parça numarası** açılır, aksi halde revizyon artar.
4. Bir kod bir kez kullanıldıktan sonra başka bir nesneye verilmez (iptal edilse bile).
5. Standart donanım opsiyon kodu olarak gösterilmez; acil tahliye ve zorunlu güvenlik fonksiyonları ücretli opsiyon değildir.

## 3. Kodlama seviyeleri

| # | Kimlik | Yapı | Örnek | Not |
|---|---|---|---|---|
| 1 | Ürün ailesi kodu | `PN-[AİLE]` | `PN-BR` | 6 aile; yeni aile yalnızca standart revizyonuyla açılır |
| 2 | Ticari model kodu | `PN-[AİLE]-[MODEL]-[VARYANT]` | `PN-BR-700-G` | MODEL: 3–4 hane (nominal sınıf/sıra), VARYANT: G, B, BG … |
| 3 | Satış konfigürasyonu | `[MODEL KODU]/[OPS].[OPS]` | `PN-BR-700-G/DS.RF` | Opsiyonlar alfabetik sırada, nokta ile ayrılır |
| 4 | Opsiyon kodu | `2 harf` | `RF, DS, DR, TW, SS, AT, RV, IO` | Yalnızca teknik olarak uyumlu modellerde sunulur |
| 5 | Alt montaj numarası | `PNA-[MODÜL]-[NNNN]` | `PNA-HD-0001` | Modül sınıfı (HD, GT, BR…) + sıra no; ürün kodundan bağımsız |
| 6 | İmalat parçası numarası | `PNP-[KAT]-[NNNNNN]` | `PNP-SM-000123` | Kategori + anlamsız sıra no |
| 7 | Satın alınan komponent | `PNC-[KAT]-[NNNNNN]` | `PNC-PU-000045` | Üretici parça no ayrı alanda tutulur |
| 8 | Teknik revizyon | `R[NN] (ürün/modül) · A, B, C (parça)` | `PN-GT-100 – R01` | Revizyon ticari kodu değiştirmez; form-fit-function değişirse yeni parça no |
| 9 | Makine seri numarası | `YYYY-NNNN` | `2027-0001` | Her fiziksel makine; BOM revizyonu, kritik komponent ve test kayıtlarına bağlanır |

## 4. Ürün aileleri

| Aile kodu | Ticari isim | Kapsam |
|---|---|---|
| `PN-HD` | PENA HAND | Bağımsız el hijyeni ve dezenfeksiyon sistemleri |
| `PN-GT` | PENA GATE | Hijyen kontrollü personel geçiş turnikeleri |
| `PN-BR` | PENA BRUSH | Motorlu taban ve çizme temizleme sistemleri |
| `PN-ST` | PENA STEP | Dezenfektan paspasları ve ayak havuzları |
| `PN-LN` | PENA LINE | Komple personel hijyen giriş hatları |
| `PN-CW` | PENA CRATE WASH | Endüstriyel kasa yıkama makineleri |

Yeni aile ancak mevcut ailelerden hiçbirine uymayan ürün için, bu standardın revizyonuyla açılır.

## 5. Ticari model kodu

`PN-[AİLE]-[MODEL]-[VARYANT]` → örnek `PN-BR-700-G`

- **PN**: PENA Makine · **AİLE**: 2 harf · **MODEL**: 3–4 hane; BRUSH'ta nominal fırça uzunluğu sınıfı (700/1200), diğer ailelerde 10'ar/100'er artan sıra (boşluk bırakılır) · **VARYANT**: konfigürasyon harfi
- Varyant harfleri: `G` turnikeli (Gate), `B` çizme yanı fırçalı (Boot), `BG` çizme + turnike. Yeni harf bu tabloya eklenmeden kullanılmaz.

### 5.1 Portföy (23 model)

| Kod | Ad | Açıklama | Modüller | Opsiyonlar |
|---|---|---|---|---|
| `PN-HD-010` | HAND 010 | Duvara monte, tek kullanıcılı dezenfektan dispenseri | HD-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-HD-020` | HAND 020 | Duvara monte, çift el dezenfeksiyon ünitesi | HD-ASM, EL-ASM, FR-ASM | IO, RF |
| `PN-HD-030` | HAND 030 | Ayaklı, çift el dezenfeksiyon ünitesi | HD-ASM, EL-ASM, FR-ASM | IO, RF |
| `PN-HD-040` | HAND 040 | Fotoselli sabun dispenseri ünitesi | HD-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-GT-100` | GATE 100 | Yer tipi çift el dezenfeksiyon turnikesi | HD-ASM, GT-ASM, EL-ASM, FR-ASM | RF, IO, SS |
| `PN-GT-110` | GATE 110 | Duvar bağlantılı çift el dezenfeksiyon turnikesi | HD-ASM, GT-ASM, EL-ASM, FR-ASM | RF, IO |
| `PN-GT-200` | GATE 200 | Çift yönlü kontrollü hijyen turnikesi | HD-ASM, GT-ASM, EL-ASM, FR-ASM | RF, IO |
| `PN-BR-700` | BRUSH 700 | 700 mm motorlu taban fırçalama ünitesi | BR-ASM, FL-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-BR-1200` | BRUSH 1200 | 1200 mm motorlu taban fırçalama ünitesi | BR-ASM, FL-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-BR-700-G` | BRUSH 700 Gate | Taban fırçası ve çift el dezenfeksiyon turnikesi | BR-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | DS, RF, IO |
| `PN-BR-1200-G` | BRUSH 1200 Gate | Uzun taban fırçası ve turnike | BR-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | DS, RF, IO |
| `PN-BR-700-B` | BRUSH 700 Boot | Taban ve çizme yanı fırçalama ünitesi | BR-ASM, BT-ASM, FL-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-BR-700-BG` | BRUSH 700 Boot Gate | Taban/çizme fırçalama ve turnike | BR-ASM, BT-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | DS, RF, IO |
| `PN-ST-100` | STEP 100 | Manuel dolumlu dezenfektan paspası | ST-ASM, FR-ASM | — |
| `PN-ST-200` | STEP 200 | Otomatik dolum ve tahliyeli paspas sistemi | ST-ASM, FL-ASM, EL-ASM, FR-ASM | IO |
| `PN-ST-200-G` | STEP 200 Gate | Otomatik paspas ve el dezenfeksiyon turnikesi | ST-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | RF, IO |
| `PN-LN-100` | LINE 100 | El yıkama ve dezenfeksiyon turnikesi | HW-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | DR, RF, IO |
| `PN-LN-200` | LINE 200 | El yıkama, dezenfektan paspası ve turnike | HW-ASM, ST-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | AT, DR, RF, IO |
| `PN-LN-300` | LINE 300 | El yıkama, motorlu taban fırçası ve turnike | HW-ASM, BR-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | DR, DS, RF, IO |
| `PN-LN-400` | LINE 400 | El yıkama, taban/çizme fırçaları ve turnike | HW-ASM, BR-ASM, BT-ASM, HD-ASM, GT-ASM, FL-ASM, EL-ASM, FR-ASM | DR, DS, RF, IO |
| `PN-CW-100` | CRATE WASH 100 | Kompakt, kabin tipi kasa yıkama makinesi | CW-ASM, FL-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-CW-200` | CRATE WASH 200 | Konveyörlü kasa yıkama makinesi | CW-ASM, CV-ASM, FL-ASM, EL-ASM, FR-ASM | DS, IO |
| `PN-CW-300` | CRATE WASH 300 | Yüksek kapasiteli modüler kasa yıkama hattı | CW-ASM, CV-ASM, FL-ASM, EL-ASM, FR-ASM | IO |

Model kodlarında çakışma kontrolü: 23 kod benzersizdir (build.py otomatik kontrol eder).

## 6. Satış konfigürasyonu ve opsiyonlar

Konfigürasyon: `[MODEL]/[OPS1].[OPS2]` (opsiyonlar alfabetik). Örnek: `PN-BR-700-G/DS.RF`.

| Opsiyon | Açıklama | Sunulduğu modeller |
|---|---|---|
| `RF` | RFID kart okuyucu | PN-HD-020, PN-HD-030, PN-GT-100, PN-GT-110, PN-GT-200, PN-BR-700-G, PN-BR-1200-G, PN-BR-700-BG, PN-ST-200-G, PN-LN-100, PN-LN-200, PN-LN-300, PN-LN-400 |
| `DS` | Ayarlanabilir kimyasal dozaj | PN-HD-010, PN-HD-040, PN-BR-700, PN-BR-1200, PN-BR-700-G, PN-BR-1200-G, PN-BR-700-B, PN-BR-700-BG, PN-LN-300, PN-LN-400, PN-CW-100, PN-CW-200 |
| `DR` | Elektrikli el kurutucu | PN-LN-100, PN-LN-200, PN-LN-300, PN-LN-400 |
| `TW` | Kâğıt havlu dispenseri | — (yalnızca standart donanım olarak) |
| `SS` | Fotoselli sabun dispenseri | PN-GT-100 |
| `AT` | Otomatik dolum ve tahliye | PN-LN-200 |
| `RV` | Çift yönlü geçiş | — (yalnızca standart donanım olarak) |
| `IO` | Harici otomasyon bağlantısı | PN-HD-010, PN-HD-020, PN-HD-030, PN-HD-040, PN-GT-100, PN-GT-110, PN-GT-200, PN-BR-700, PN-BR-1200, PN-BR-700-G, PN-BR-1200-G, PN-BR-700-B, PN-BR-700-BG, PN-ST-200, PN-ST-200-G, PN-LN-100, PN-LN-200, PN-LN-300, PN-LN-400, PN-CW-100, PN-CW-200, PN-CW-300 |

Notlar: `RV` ayrı opsiyon olarak sunulmaz; çift yönlü geçiş GT-200'de standarttır. `AT` ST-200 ve ST-200-G'de standarttır, yalnızca LN-200'de opsiyondur. `SS` ve `TW` LN-100'de standarttır.

## 7. Alt montaj, imalat parçası ve komponent numaraları

### 7.1 Modül sınıfları (alt montaj ön eki)

| Sınıf | Ad | Faz |
|---|---|---|
| `HD-ASM` | El dezenfeksiyon modülü | 1 |
| `GT-ASM` | Turnike ve geçiş kontrol modülü | 1 |
| `BR-ASM` | Taban fırçalama modülü | 1 |
| `BT-ASM` | Çizme yanı (konç) fırçalama modülü | 2 |
| `ST-ASM` | Dezenfektan paspas / ayak havuzu modülü | 2 |
| `FL-ASM` | Su ve kimyasal dozaj modülü | 1 |
| `EL-ASM` | Elektrik ve otomasyon modülü | 1 |
| `FR-ASM` | Paslanmaz şase ve gövde modülü | 1 |
| `HW-ASM` | El yıkama modülü (öneri) | 2 |
| `CW-ASM` | Kasa yıkama kabini / tank-pompa modülü (öneri) | 3 |
| `CV-ASM` | Konveyör modülü (öneri) | 3 |

Benzersiz alt montaj numarası: `PNA-[sınıf 2 harf]-[4 hane]` → `PNA-HD-0001`. Aynı modülün farklı varyantları (örn. tek/çift el) ayrı PNA numarası alır.

### 7.2 İmalat parçası `PNP-[KAT]-[6 hane]`

| Kat | Açıklama |
|---|---|
| `SM` | Sac metal (lazer, büküm) |
| `TM` | Talaşlı imalat |
| `KN` | Kaynaklı konstrüksiyon |
| `TB` | Boru / profil büküm |
| `PL` | Plastik imalat parça |

### 7.3 Satın alınan komponent `PNC-[KAT]-[6 hane]`

| Kat | Açıklama |
|---|---|
| `PU` | Pompa |
| `SN` | Sensör |
| `VL` | Valf, filtre, çekvalf |
| `MT` | Motor / motor-redüktör |
| `EL` | Elektrik-elektronik (kart, PLC, LED, kontaktör) |
| `PS` | Güç kaynağı |
| `CN` | Konnektör |
| `HS` | Hortum, rakor, drenaj bağlantısı |
| `BG` | Bağlantı elemanı, ayak |
| `FR` | Fırça |
| `RL` | Rulman / yatak |
| `TR` | Turnike mekanizması |
| `CK` | Kimyasal dozaj ekipmanı |
| `NZ` | Nozül |
| `TK` | Tank / bidon |

Her PNC kaydında ayrıca: üretici, üretici parça no, onaylı tedarikçi(ler), muadil parça listesi tutulur.

## 8. Revizyon ve seri numarası

- Ürün/modül revizyonu: `R00` (tasarım taslağı), `R01` (ilk onaylı) … Örnek: `PN-GT-100 – R01`.
- Parça revizyonu: `A, B, C…` (taslakta `-` veya `0`). Revizyon değişikliği bir Mühendislik Değişiklik Bildirimi (ECN-YYYY-NNN) ile yapılır.
- Seri numarası: `YYYY-NNNN` (örn. `2027-0001`), yıl içinde sıralı, tüm aileler için ortak sayaç. Seri no kaydı: model + konfigürasyon + BOM revizyonu + kritik komponent seri/lot no (pompa, motor, kontrol kartı, turnike mekanizması) + test raporu no + üretim tarihi + müşteri.

## 9. Uluslararası sistemlerle ilişki

**IEC 81346:** IEC 81346, endüstriyel sistemlerde nesneleri fonksiyon (=), ürün (-) ve yer (+) bakış açılarıyla tanımlayan referans tanımlama sistemidir. PENA modül sınıfları (HD-ASM, GT-ASM…) ürün bakış açısındaki ana bileşenlere karşılık gelir; elektrik şemalarında ve makine üzerindeki etiketlerde IEC 81346 tarzı tanımlar kullanılabilir (ör. =GT1-M1 turnike tahrik motoru, +PNL1 pano). Bu tanımlar 'makinedeki konumu/işlevi' anlatır; PNA/PNP/PNC parça numaralarının yerine geçmez, onlarla eşleştirilir.

**GS1 / GTIN:** GTIN, GS1 tarafından ticari ürünlere verilen küresel ürün numarasıdır (GS1 Türkiye üyeliği ve firma ön eki gerekir). Önerilen ilişki: her satış konfigürasyonuna (örn. PN-BR-700-G/DS.RF) gerektiğinde bir GTIN atanır; teknik revizyon GTIN'i değiştirmez. Seri numarası, GS1 Dijital Bağlantı / SGTIN ile QR etikette GTIN + seri no olarak taşınabilir. PENA iç kodları GTIN'in yerine geçmez; GTIN yalnızca dış ticaret ve dağıtım kanalları için gereklidir.

## 10. SolidWorks dosya yönetimi

| Dosya türü | Ad kuralı |
|---|---|
| Montaj (modül) | `PNA-HD-0001.SLDASM` |
| Ürün üst montajı | `PN-BR-700-G.SLDASM` |
| Sac metal parça | `PNP-SM-000123.SLDPRT` |
| Talaşlı parça | `PNP-TM-000202.SLDPRT` |
| Satın alınan komponent | `PNC-MT-000204.SLDPRT / .STEP` |
| Teknik resim | `PNP-SM-000123.SLDDRW` |
| Yayınlanan resim (revizyonlu) | `PNP-SM-000123_RevB.pdf / .DXF` |
| Revizyon kaydı | `SolidWorks özel özellikleri + ECN-2027-001` |

Kurallar:
- Dosya adı = parça numarası (revizyon dosya adına yazılmaz; `Revision` özel özelliğinde tutulur). Yalnızca yayınlanan PDF/DXF revizyon ekini taşır.
- Zorunlu özel özellikler: `PartNo`, `Description`, `Material`, `Revision`, `Type (M/S/A)`, `Module`, `DrawnBy`, `Weight`.
- Satın alınan komponent modelleri `PNC-...` adıyla ayrı kütüphane klasöründe tutulur; üretici CAD dosyası yeniden adlandırılarak kopyalanır (lisans koşulları korunur).
- Klasör yapısı: `01_Moduller/HD-ASM/`, `02_Urunler/PN-BR-700-G/`, `03_Kutuphane/PNC/`, `04_Yayin/PDF-DXF/`, `05_ECN/`.
- Mevcut dosyalar (`pena_hijyen_bariyeri_model_01/PENA01 LZ 001.SLDPRT`, `PENA01 MON 001.SLDASM`) bu standarda geçişte PNP-SM / PNA numaralarına eşleştirilmeli; eski ad `LegacyName` özelliğinde saklanmalıdır.
- PDM yazılımı (örn. SOLIDWORKS PDM) kullanılmıyorsa numara havuzu `PENA_Urun_Ana_Veri.xlsx` içinde ayrı bir sayfada tek kişi tarafından yönetilmelidir.
