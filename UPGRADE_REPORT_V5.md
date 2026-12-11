# Spektral Nabız V5 — uygulama ve teslimat raporu

Tarih: 11 Aralık 2026

## İncelenen temel mimari

- Frontend: Streamlit arayüzü, özel HTML/JavaScript Zeta bileşeni.
- Backend: Python; EKG işleme, öneri kuralları ve Firebase Realtime Database bağlantısı.
- Görselleştirme: Plotly canlı EKG grafiği; yeni 3D görseller tarayıcı tarafında WebGL.
- Mevcut ZIP'te ESP32 firmware kaynağı veya Google Colab'de eğitilmiş duygu sınıflandırma modeli/API istemcisi bulunmadı. Mevcut analiz `recommendations.py` içinde BPM ve varsa RMSSD'ye dayanan kural motorudur.

## Değiştirilen dosyalar

- `zeta_component/index.html`: Eski atomik/kadran görselinin yerine GLB 3D kalp görüntüleyicisi, 360° kamera kontrolü, otomatik dönüş, spektral parçacık/çizgi katmanı, durum etiketi, veri kaynağı göstergesi, BPM senkronlu görsel nabız ve ilk açılış katmanı eklendi. Mevcut mikrofon, iki alkışla etkinleşme, sürekli konuşma tanıma ve Zeta komut protokolü korundu.
- `zeta_assistant.py`: Bileşene yalnızca mevcut oturumun BPM/kaynak/test durumu aktarılacak şekilde genişletildi.
- `sections/analysis.py`: Canlı veri tazeliği kontrolü eklendi; sentetik test verisi ayrı etiketlendi; altı durum küresi ve Zeta'ya biyometrik durum aktarımı eklendi.
- `app.py`: Sayfa değişiminde hafif giriş animasyonu eklendi; normal otomatik yenileme sırasında geçiş efekti tetiklenmez.
- `styles.py`: Kart, gezinme, düğme ve sayfa geçişleri için kontrollü animasyonlar ile hareket azaltma tercihi eklendi.
- `README.md`: V5 3D sistem açıklaması, sınırlılıklar ve çalıştırma komutları eklendi.

## Yeni dosyalar

- `sections/biometric_viz.py`: Altı Three.js fizyolojik durum küresi.
- `assets/models/HEART_MODEL_SOURCE.md`: Kalp modelinin kaynak, lisans ve teknik sınırlılık notu.
- `UPGRADE_REPORT_V5.md`: Bu rapor.

## 3D kalp kaynağı ve lisans

Zeta kalbi, Mint'in “Anatomical Human Heart” GLB dosyasından yüklenir. Kaynak sayfası CC0 1.0 Universal lisansı ve 18,534 üçgen / tek mesh / üç gömülü doku bilgisini bildirir. GLB dosyasının kendisi bu ZIP'e kopyalanmadı; tarayıcı tarafından kaynak CDN'den istenir. Bu nedenle yayın ortamında CDN ve internet erişimi gereklidir.

Model tek mesh ve statiktir; animasyon klibi veya morph target içermez. Görsel nabız, güncel BPM başına bir periyoda ayarlanan bütün görüntüleyici ölçek animasyonudur; anatomik sistol-diyastol veya doku deformasyonu simülasyonu değildir. Model, tıbbi açıdan doğrulanmış tam anatomik atlas olarak kabul edilmemelidir.

## Gerçek veriye bağlı özellikler

- EKG örnek tamponu, BPM, SDNN ve RMSSD mevcut Python/Firebase işleme hattından gelmeye devam eder.
- Zeta çevresindeki BPM alanı yalnızca güncel ESP32/Firebase verisi veya açıkça seçilmiş sentetik test modu için değer gösterir.
- Durum küreleri mevcut `recommendations.py` anahtarına göre bir sınıfı vurgular. Altı sınıf duygu algılama değildir; fizyolojik eğilim sınıflarıdır.
- Gerçek ölçüm mevcut değil veya canlı veri güncel değilse Zeta BPM alanı `— BPM` / `VERİ BEKLENİYOR` gösterir.

## Bağımlılıklar ve çalıştırma

Python bağımlılıkları değişmedi. `requirements.txt` aynıdır. Tarayıcı tarafı 3D bileşenleri `@google/model-viewer` ve Three.js modüllerini CDN'den yükler. Çalıştırma: `pip install -r requirements.txt` ardından `streamlit run app.py`.

## Doğrulama ve tamamlanmayan işler

- `python -m py_compile` ile değiştirilen Python dosyaları sözdizimi kontrolünden geçti.
- `bash tests/run_all.sh` testleri geçti (`hatalı: 0`, auth, güvenlik, smoke kontrolleri OK).
- Node.js `--check` ile Zeta ve 3D küre JavaScript kodlarının sözdizimi kontrolü geçti.
- Bu çalışma ortamında Streamlit paketi kurulu olmadığı ve ESP32/Firebase canlı cihaz erişimi bulunmadığı için uygulama tarayıcıda açılarak uçtan uca test edilemedi; canlı donanım veri akışı ve mobil cihaz testi doğrulanmadı.
- GLB dosyası ZIP içine yerel olarak gömülmedi; CDN üzerinden alınır.
- Tam anatomik iç kesit, ayrı dört odacık/kapak geometrisi, küçük arteriyol-kılcal damar ağı ve tıbbi uzman doğrulaması tamamlanmış değildir.
- ZIP içinde Colab modeli/API bulunmadığı için istenen altı temel duygu (mutlu, üzgün, nötr vb.) için gerçek bir yapay zekâ duygu sınıflandırması eklenmedi.
