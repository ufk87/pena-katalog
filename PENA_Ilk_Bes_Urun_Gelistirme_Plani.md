# PENA – İlk Beş Ürün Geliştirme Planı

**Doküman:** PENA-PRJ-001 eki · **Tarih:** 29.11.2026 · **Dönem:** Aralık 2026 – Kasım 2027

> Sorumlular rol bazındadır; kişi ataması proje yöneticisi tarafından yapılır. Tarihler planlama hedefidir.

## 1. Öncelik ve modül bağımlılığı

| Öncelik | Model | Geliştirme hedefi | Modüller | Bağımlılık |
|---|---|---|---|---|
| 1 | PN-HD-020 | El dezenfeksiyon teknolojisi (HD-ASM) | HD, EL, FR | — |
| 2 | PN-GT-100 | Turnike ve geçiş kontrol platformu (GT-ASM) | HD, GT, EL, FR | HD-ASM arayüzü (Şub 2027), HD-ASM R01 (Nis 2027) |
| 3 | PN-BR-700 | Motorlu fırça + dozaj (BR-ASM, FL-ASM) | BR, FL, EL, FR | Bağımsız; HD ile paralel |
| 4 | PN-BR-700-G | Modüllerin birleşimi | BR, HD, GT, FL, EL, FR | HD-ASM R01 + GT-ASM R01 + BR-ASM R01 (Tem 2027) |
| 5 | PN-ST-200-G | Otomatik paspas modülü (ST-ASM) | ST, HD, GT, FL, EL, FR | GT-ASM R01; ST-ASM Faz 2 |

## 2. Takvim

| No | Ürün | Görev | Sorumlu | Başlangıç | Bitiş | Ön koşul | Çıktı | Karar noktası | Risk |
|---|---|---|---|---|---|---|---|---|---|
| T01 | Genel | Kodlama standardı PENA-STD-001 ve PDM klasör yapısının devreye alınması | Proje Yöneticisi | 01.12.2026 | 31.12.2026 | — | Onaylı standart, SolidWorks şablonları | Standart onayı | Ekip uyumu |
| T02 | PN-HD-020 | Rakip analizi + 3–5 müşteri ihtiyaç görüşmesi | Ar-Ge Müh. (Mekanik) + Satış | 01.12.2026 | 15.01.2027 | — | İhtiyaç raporu | — | Az sayıda görüşme |
| T03 | PN-HD-020 | HD-ASM teknik şartname ve fonksiyon şeması | Ar-Ge Müh. (Mekanik + Elektrik) | 15.12.2026 | 31.01.2027 | T02 | Şartname, P&ID, elektrik blok şeması | Şartname onayı | Gereksinim belirsizliği |
| T04 | PN-HD-020 | Pompa, sensör, nozül, kart komponent araştırması ve numune | Satın Alma + Elektrik Müh. | 15.01.2027 | 28.02.2027 | T03 | Seçilmiş komponent listesi | Pompa tipi kararı | Tedarik süresi |
| T05 | PN-HD-020 | SolidWorks tasarımı, ilk BOM, ön maliyet | Ar-Ge Müh. (Mekanik) | 01.02.2027 | 15.03.2027 | T04 | Montaj + teknik resim, BOM R00, maliyet | Hedef maliyet kontrolü | — |
| T06 | PN-HD-020 | Prototip üretimi ve fonksiyon/dayanım testleri | Üretim + Kalite | 15.03.2027 | 30.04.2027 | T05 | Prototip, test raporu, HD-ASM R01 | HD-ASM arayüz dondurma | Dozaj tekrarlanabilirliği |
| T07 | PN-HD-020 | Uygunluk ön değerlendirmesi + pilot müşteri | Kalite + Satış | 01.05.2027 | 30.06.2027 | T06 | Risk değerlendirmesi, pilot raporu | Üretime geçiş kararı | Saha geri bildirimi |
| T08 | PN-GT-100 | Turnike mekanizması alım/yapım analizi ve GT-ASM şartnamesi | Ar-Ge Müh. (Mekanik) | 01.02.2027 | 31.03.2027 | T03 (HD-ASM arayüzü) | Karar raporu, şartname | Alım / yapım kararı | Mekanizma maliyeti |
| T09 | PN-GT-100 | GT-ASM + EL-ASM tasarımı, HD-ASM entegrasyonu | Ar-Ge Müh. (Mekanik + Elektrik) | 01.04.2027 | 31.05.2027 | T08, T06 | Montaj, BOM, kontrol yazılım bloğu | Tasarım gözden geçirme | Acil tahliye çözümü |
| T10 | PN-GT-100 | Prototip, çevrim ömrü ve acil tahliye testleri | Üretim + Kalite | 01.06.2027 | 31.07.2027 | T09 | Prototip, test raporu, GT-ASM R01 | GT-ASM dondurma | Çevrim ömrü |
| T11 | PN-BR-700 | BR-ASM araştırma, şartname ve fonksiyon şeması | Ar-Ge Müh. (Mekanik) | 15.01.2027 | 15.03.2027 | — | Şartname, su/kimyasal şeması | Motor/fırça konsept kararı | Islak ortam koruması |
| T12 | PN-BR-700 | SolidWorks tasarımı, BOM, ön maliyet | Ar-Ge Müh. (Mekanik) | 15.03.2027 | 15.05.2027 | T11 | Montaj, BOM, maliyet | Hedef maliyet | — |
| T13 | PN-BR-700 | Prototip ve temizleme/dayanım testleri | Üretim + Kalite | 15.05.2027 | 31.07.2027 | T12 | Test raporu, BR-ASM R01 | BR-ASM dondurma | Fırça aşınması |
| T14 | PN-BR-700-G | Üç modülün entegrasyon tasarımı (ortak şase + EL-ASM) | Ar-Ge Müh. (Mekanik + Elektrik) | 01.08.2027 | 15.09.2027 | T06, T10, T13 | Entegre montaj, çok seviyeli BOM | Modülerlik gözden geçirme | Arayüz uyumsuzluğu |
| T15 | PN-BR-700-G | Prototip ve sistem testleri | Üretim + Kalite | 15.09.2027 | 31.10.2027 | T14 | Prototip, test raporu | Pilot kararı | — |
| T16 | PN-BR-700-G | Pilot müşteri hazırlığı | Satış + Servis | 01.11.2027 | 30.11.2027 | T15 | Pilot planı | Pilot onayı | — |
| T17 | PN-ST-200-G | ST-ASM (otomatik paspas) konsept, şartname, komponent | Ar-Ge Müh. (Mekanik + Elektrik) | 01.06.2027 | 31.08.2027 | T10 (GT-ASM yükü sonrası) | Şartname, komponent listesi | Otomatik dolum yöntemi kararı | Seviye ölçümü |
| T18 | PN-ST-200-G | ST-ASM tasarımı + GT/HD entegrasyonu | Ar-Ge Müh. (Mekanik) | 01.09.2027 | 31.10.2027 | T17, T10 | Montaj, BOM | Tasarım gözden geçirme | — |
| T19 | PN-ST-200-G | Prototip üretimi ve ilk testler | Üretim + Kalite | 01.11.2027 | 30.11.2027 | T18 | Prototip, ön test raporu | Devam kararı | Islak alan elektrik güvenliği |

## 3. Ay bazında görünüm

| Görev | Ara 26 | Oca 27 | Şub 27 | Mar 27 | Nis 27 | May 27 | Haz 27 | Tem 27 | Ağu 27 | Eyl 27 | Eki 27 | Kas 27 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 Genel | ■ |  |  |  |  |  |  |  |  |  |  |  |
| T02 PN-HD-020 | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| T03 PN-HD-020 | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| T04 PN-HD-020 |  | ■ | ■ |  |  |  |  |  |  |  |  |  |
| T05 PN-HD-020 |  |  | ■ | ■ |  |  |  |  |  |  |  |  |
| T06 PN-HD-020 |  |  |  | ■ | ■ |  |  |  |  |  |  |  |
| T07 PN-HD-020 |  |  |  |  |  | ■ | ■ |  |  |  |  |  |
| T08 PN-GT-100 |  |  | ■ | ■ |  |  |  |  |  |  |  |  |
| T09 PN-GT-100 |  |  |  |  | ■ | ■ |  |  |  |  |  |  |
| T10 PN-GT-100 |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| T11 PN-BR-700 |  | ■ | ■ | ■ |  |  |  |  |  |  |  |  |
| T12 PN-BR-700 |  |  |  | ■ | ■ | ■ |  |  |  |  |  |  |
| T13 PN-BR-700 |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| T14 PN-BR-700-G |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| T15 PN-BR-700-G |  |  |  |  |  |  |  |  |  | ■ | ■ |  |
| T16 PN-BR-700-G |  |  |  |  |  |  |  |  |  |  |  | ■ |
| T17 PN-ST-200-G |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |
| T18 PN-ST-200-G |  |  |  |  |  |  |  |  |  | ■ | ■ |  |
| T19 PN-ST-200-G |  |  |  |  |  |  |  |  |  |  |  | ■ |

## 4. Ürün bazında mevcut durum

### PN-HD-020
- **Mevcut aşama:** Pazar ve rakip araştırması (1/15)
- **Sonraki görev:** Müşteri ihtiyaç görüşmeleri (3–5 tesis) ve HD-ASM teknik şartnamesi
- **Teknik eksikler:** Pompa tipi kararı (diyafram / peristaltik); Nozül ve püskürtme açısı; Kontrol kartı: hazır kart mı PENA kartı mı; Ölçüler
- **Tedarik ihtiyaçları:** Dozaj pompası numuneleri (2–3 tedarikçi); IR sensör numuneleri; Nozül seti; 24 V güç kaynağı
- **Prototip:** Başlamadı · **Test:** Başlamadı
- **Hedef:** 30.04.2027 (HD-ASM R01 donma) / 30.06.2027 pilot

### PN-GT-100
- **Mevcut aşama:** Pazar ve rakip araştırması (1/15)
- **Sonraki görev:** Turnike mekanizması alım/yapım karar analizi; HD-ASM arayüz tanımı
- **Teknik eksikler:** Turnike mekanizması kaynağı; Acil tahliye çözümü; RFID protokolü; HD-ASM ↔ GT-ASM sinyal arayüzü
- **Tedarik ihtiyaçları:** Turnike mekanizması teklifleri; Kilit bobini; LED göstergeler; RFID okuyucu numunesi
- **Prototip:** Başlamadı · **Test:** Başlamadı
- **Hedef:** 31.07.2027 (GT-ASM R01) / 31.08.2027 pilot

### PN-BR-700
- **Mevcut aşama:** Pazar ve rakip araştırması (1/15)
- **Sonraki görev:** Motor-redüktör ve fırça tedarikçi araştırması; su/kimyasal devre fonksiyon şeması
- **Teknik eksikler:** Motor gücü ve devir; Fırça çapı ve kıl tipi; Islak ortam IP sınıfı; Su/kimyasal tüketim hedefi
- **Tedarik ihtiyaçları:** Motor-redüktör teklifleri; Fırça numuneleri; Solenoid valf; Enjektör/dozaj pompası; Rulman/yatak
- **Prototip:** Başlamadı · **Test:** Başlamadı
- **Hedef:** 31.07.2027 (BR-ASM R01) / 31.08.2027 pilot

### PN-BR-700-G
- **Mevcut aşama:** Pazar ve rakip araştırması (1/15)
- **Sonraki görev:** HD-ASM, GT-ASM, BR-ASM R01 sonrası entegrasyon tasarımı (Ağustos 2027)
- **Teknik eksikler:** Üç modülün ortak şase arayüzü; Ortak EL-ASM yazılım bloğu; Toplam ölçüler
- **Tedarik ihtiyaçları:** Modüllerden gelir; ek olarak entegrasyon şase malzemesi
- **Prototip:** Başlamadı (modül bağımlılığı) · **Test:** Başlamadı
- **Hedef:** 31.10.2027 prototip / 30.11.2027 pilot kararı

### PN-ST-200-G
- **Mevcut aşama:** Pazar ve rakip araştırması (1/15)
- **Sonraki görev:** ST-ASM (otomatik paspas) konsept ve tedarikçi araştırması (Haziran 2027)
- **Teknik eksikler:** Otomatik dolum/tahliye mantığı; Seviye ölçüm yöntemi; Havuz ölçüleri; Islak alanda turnike koruması
- **Tedarik ihtiyaçları:** Seviye sensörü; Motorlu tahliye vanası; Dozaj pompası
- **Prototip:** Başlamadı · **Test:** Başlamadı
- **Hedef:** 30.11.2027 prototip

## 5. Geliştirme aşamaları (her ürün için)

1. Pazar ve rakip araştırması
2. Müşteri ihtiyaçlarının belirlenmesi
3. Teknik şartname
4. Fonksiyon şeması
5. Komponent araştırması
6. SolidWorks tasarımı
7. İlk BOM
8. Tedarikçi fiyat teklifleri
9. Ön maliyet hesabı
10. Prototip üretimi
11. Fonksiyon testleri
12. Güvenlik ve uygunluk değerlendirmesi
13. Tasarım revizyonları
14. Pilot müşteri uygulaması
15. Üretime geçiş

## 6. Müşteri görüşmelerinin zamanlaması
- Ara 2026 – Oca 2027: yalnızca 3–5 müşteriyle ihtiyaç doğrulama (satış ziyareti değil).
- Şartname + SolidWorks tasarımı + render + ön maliyet + hedef fiyat + kısa tanıtım dokümanı hazır olduğunda (HD-020 için ≈ Mar 2027) kapsamlı görüşmeler.
- Çalışan prototip hazır olduğunda pilot müşteri ziyaretleri (HD-020 ≈ May–Haz 2027).

## 7. Uygunluk notu
Makine Yönetmeliği (EU) 2023/1230, 20.01.2027'den itibaren 2006/42/EC'nin yerini alır. Ayrıca LVD 2014/35/EU, EMC 2014/30/EU ve ilgili uyumlaştırılmış standartlar (EN ISO 12100 risk değerlendirmesi, EN 60204-1 makine elektrik donanımı, EN ISO 13849-1 güvenlik fonksiyonları, gıda makineleri için EN 1672-2 hijyen gereklilikleri) değerlendirilmelidir. Turnikelerde acil tahliye ve kaçış yolu gereklilikleri bina/yangın mevzuatıyla birlikte ele alınmalıdır. Bu liste uzman tarafından doğrulanmalıdır.

## 8. Yeni ürün geliştirme kuralı (her yeni model öncesi)
1. Mevcut modüllerin hangileri kullanılabilir? 2. Yeni mekanizma gerçekten gerekli mi? 3. Kontrol sistemi yeniden kullanılabilir mi? 4. Mevcut pompa/sensör/elektrik komponentleri yeterli mi? 5. Ortak parça oranı nedir? 6. Müşteriye anlamlı avantaj var mı? 7. Ayrı ürün olarak tanımlanması gerekli mi?
