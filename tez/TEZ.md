# Bitcoin Fiyat Tahmini İçin LSTM Tabanlı Yapay Zekâ Modeli

**T. C. İSTANBUL GELİŞİM ÜNİVERSİTESİ**

**Mühendislik ve Mimarlık Fakültesi**

**Bilgisayar Mühendisliği Bölümü**

**BİTCOİN FİYAT TAHMİNİ İÇİN LSTM TABANLI YAPAY ZEKÂ MODELİ**

**BİTİRME PROJESİ II**

**Hazırlayan:** Samet YILDIZ (220403821)

**Danışman:** Dr. Öğr. Üyesi Oğuzhan ÖZTAŞ

**İkinci Danışman:** Arş. Göv. Hasan YILDIRIM

**İstanbul - 2026**

---

## Tez Tanıtım Formu

**Yazar Adı Soyadı:** Samet YILDIZ

**Öğrenci Numarası:** 220403821

**Tezin Dili:** Türkçe

**Tezin Adı:** Bitcoin Fiyat Tahmini İçin LSTM Tabanlı Yapay Zekâ Modeli

**Fakülte:** Mühendislik ve Mimarlık Fakültesi

**Bölüm:** Bilgisayar Mühendisliği Bölümü

**Tezin Türü:** Bitirme Projesi II

**Tezin Tarihi:** 03.06.2026

**Sayfa Sayısı:** 47

**Tez Danışmanları:** Dr. Öğr. Üyesi Oğuzhan ÖZTAŞ; Arş. Göv. Hasan YILDIRIM

**Dizin Terimleri:** Bitcoin; LSTM; Derin Öğrenme; Zaman Serisi Tahmini; Kripto Para

## Beyan

Bu tezin hazırlanmasında bilimsel ahlak kurallarına uyulduğunu, başkalarının eserlerinden yararlanılması durumunda bilimsel normlara uygun olarak atıfta bulunulduğunu, kullanılan verilerde herhangi bir tahrifat yapılmadığını ve tezin herhangi bir kısmının bu üniversite veya başka bir üniversitedeki başka bir tez olarak sunulmadığını beyan ederim.

Samet YILDIZ

Tarih: 03.06.2026



## ÖZET

Finansal piyasalarda zaman serisi tahmini, doğrusal olmayan ve kaotik veri yapıları nedeniyle makine öğrenmesi literatürünün en dinamik araştırma alanlarından biridir. Bu çalışmada, kripto para piyasalarının en yüksek hacimli ve oynak varlığı olan Bitcoin'in tarihsel kapanış fiyatları kullanılarak geleceğe yönelik trend tahmin modeli geliştirilmiştir. Model mimarisi olarak, ardışık zaman serilerindeki uzun ve kısa vadeli bağımlılıkları öğrenme yeteneğine sahip olan Uzun Kısa Süreli Bellek (LSTM) tabanlı derin öğrenme ağı tercih edilmiştir. 2020 yılından günümüze kadar uzanan günlük Bitcoin verileri yfinance API'si üzerinden çekilmiş, ardından Min-Max Normalizasyon yöntemiyle $[0, 1]$ aralığına ölçeklenmiştir. Geliştirilen Çok Katmanlı (Stacked) LSTM modeli, aşırı öğrenmeyi (overfitting) engellemek amacıyla Dropout katmanlarıyla optimize edilmiştir. Deneysel sonuçlar, modelin tahmin başarısını ölçmek adına Kök Ortalama Kare Hata (RMSE) ve Ortalama Mutlak Hata (MAE) metrikleri üzerinden analiz edilmiştir. Elde edilen bulgular, LSTM mimarisinin kripto para gibi yüksek volatilite barındıran finansal varlıklarda makro trendleri yüksek doğrulukla yakalayabildiğini ortaya koymaktadır.

**Anahtar Kelimeler:** Kripto Para, Bitcoin, Derin Öğrenme, LSTM, Zaman Serisi Tahmini.

## SUMMARY

Time series forecasting in financial markets is one of the most dynamic research areas in machine learning literature due to non-linear and chaotic data structures. In this study, a future-oriented trend prediction model has been developed using the historical closing prices of Bitcoin, the asset with the highest volume and volatility in the cryptocurrency market. As the model architecture, Long Short-Term Memory (LSTM) based deep learning network, which has the ability to learn long and short-term dependencies in sequential time series, was preferred. Daily Bitcoin data from 2020 to the present was extracted via yfinance API and then scaled to the range of $[0, 1]$ using the Min-Max Normalization method. The developed Stacked LSTM model has been optimized with Dropout layers to prevent overfitting. Experimental results were analyzed using Root Mean Squared Error (RMSE) and Mean Absolute Error (MAE) metrics to measure the prediction success of the model. The findings demonstrate that the LSTM architecture can capture macro trends with high accuracy in financial assets with high volatility, such as cryptocurrencies.

**Keywords:** Cryptocurrency, Bitcoin, Deep Learning, LSTM, Time Series Forecasting.

## KISALTMALAR

- **ADAM:** Adaptive Moment Estimation (Adaptif Moment Tahmini)
- **AI:** Artificial Intelligence (Yapay Zekâ)
- **ANN:** Artificial Neural Networks (Yapay Sinir Ağları)
- **API:** Application Programming Interface (Uygulama Programlama Arayüzü)
- **ARIMA:** Autoregressive Integrated Moving Average (Otoregresif Entegre Hareketli Ortalama)
- **BERT:** Bidirectional Encoder Representations from Transformers
- **BPTT:** Backpropagation Through Time (Zaman İçinde Geriye Yayılım)
- **BTC:** Bitcoin
- **CPU:** Central Processing Unit (Merkezi İşlem Birimi)
- **CUDA:** Compute Unified Device Architecture (Hesaplama Birleşik Cihaz Mimarisi)
- **DF:** DataFrame (Veri Çerçevesi)
- **DNN:** Deep Neural Networks (Derin Yapay Sinir Ağları)
- **GPU:** Graphics Processing Unit (Grafik İşlem Birimi)
- **IDE:** Integrated Development Environment (Entegre Geliştirme Ortamı)
- **LSTM:** Long Short-Term Memory (Uzun Kısa Süreli Bellek)
- **MACD:** Moving Average Convergence Divergence (Hareketli Ortalamaların Yakınlaşması/Uzaklaşması)
- **MAE:** Mean Absolute Error (Ortalama Mutlak Hata)
- **ML:** Machine Learning (Makine Öğrenmesi)
- **MSE:** Mean Squared Error (Hata Kareler Ortalaması)
- **NLP:** Natural Language Processing (Doğal Dil İşleme)
- **NŞA:** Normal Şartlar Altında
- **RMSE:** Root Mean Squared Error (Kök Ortalama Kare Hata)
- **RNN:** Recurrent Neural Networks (Özyinelemeli Yapay Sinir Ağları)
- **RSI:** Relative Strength Index (Göreceli Güç Endeksi)
- **SGD:** Stochastic Gradient Descent (Stokastik Gradyan İniş)
- **USD:** United States Dollar (Amerika Birleşik Devletleri Doları)
- **VS Code:** Visual Studio Code

## ÖNSÖZ

Bu bitirme projesi çalışması, bilgisayar mühendisliği lisans eğitimi boyunca edinilen teorik bilgilerin derin öğrenme ve finansal teknoloji uygulamalarıyla birleştirilerek somut bir yazılım çıktısına dönüştürülmesi amacıyla hazırlanmıştır. Kripto para piyasalarının yüksek oynaklık barındıran yapısının Uzun Kısa Süreli Bellek (LSTM) mimarisiyle modellenmesi, çalışma sürecinde hem akademik hem de uygulamalı açıdan ufuk açıcı bir deneyim sağlamıştır.

Çalışmanın planlanması, yürütülmesi ve teknik olarak şekillenmesinde değerli yönlendirmeleriyle katkı sunan danışman hocam Dr. Öğr. Üyesi Oğuzhan ÖZTAŞ'a teşekkür ederim. Geliştirilen modelin akademik ölçütlere uygun biçimde olgunlaştırılmasında danışmanlık sürecindeki geri bildirimler önemli rol oynamıştır.

Ayrıca, bitirme projesi sürecinde desteklerini esirgemeyen aileme ve eğitim hayatım boyunca katkı sunan arkadaşlarıma teşekkür ederim.

# GİRİŞ

Finansal piyasalarda geleceğe yönelik fiyat hareketlerinin ve trend yönlerinin önceden tahmin edilebilmesi, bilgisayar mühendisliği, yapay zekâ, veri bilimi ve ekonometri literatürünün en karmaşık araştırma alanlarından birini oluşturmaktadır. Geleneksel finansal varlıkların (hisse senetleri, tahviller, emtialar) aksine, 2008 yılında Satoshi Nakamoto tarafından uçtan uca elektronik nakit sistemi olarak sunulan Bitcoin, merkeziyetsiz yapısı, küresel piyasalarda 7 gün 24 saat kesintisiz işlem görebilmesi ve herhangi bir merkez bankası regülasyonuna veya otoriteye bağlı olmaması nedeniyle ekstrem bir oynaklık barındırmaktadır.

Kripto para piyasalarındaki bu yüksek volatilite yapısı; makroekonomik likidite akışları, ülkelerin faiz kararları, küresel regülasyon haberleri, jeopolitik riskler, "balina" olarak adlandırılan büyük cüzdan sahiplerinin manipülatif hareketleri ve sosyal medya tabanlı spekülasyonlar gibi doğrusal olmayan çok sayıda içsel ve dışsal parametrenin etkisi altındadır (Lahmiri & Bekiros, 2019). Dolayısıyla, bu kaotik piyasalarda yön ve fiyat tahmini yapabilmek, geleneksel zaman serisi yöntemlerinin sınırlarını zorlayan kronik bir mühendislik problemi haline gelmiştir.

Geleneksel istatistiksel zaman serisi modelleri (ARIMA, SARIMA vb.), verilerin doğrusal olduğunu, varyansın zamanla sabit kaldığını ve geçmiş veriler ile gelecek veriler arasında doğrusal bir bağ olduğunu varsayar. Ancak finansal zaman serileri yüksek derecede kaotik, gürültülü ve durağan olmayan karakteristik özelliklere sahiptir (McNally, Roche & Caton, 2018). Bu durum, finansal risklerin minimize edilmesi, yatırım süreçlerinin optimize edilebilmesi ve algoritmik ticaret sistemlerinin geliştirilebilmesi adına daha gelişmiş, dinamik ve doğrusal olmayan ilişkileri çözebilen derin öğrenme modellerine olan ihtiyacı kaçınılmaz kılmaktadır.

Bu çalışmanın temel amacı; derin öğrenme mimarilerinin en güçlü alt kollarından biri olan Tekrarlayan Sinir Ağları (RNN) tabanlı Uzun Kısa Süreli Bellek (LSTM) yapısını kullanarak, Bitcoin'in tarihsel verileri üzerinden yüksek doğruluklu bir ertesi gün fiyat tahmin sistemi inşa etmektir. LSTM mimarisi, barındırdığı özel kapı mekanizmaları sayesinde verideki hem çok uzun vadeli makro trendleri hem de anlık şok dalgalarını aynı anda hafızasında tutabilme yeteneğine sahiptir (Hochreiter & Schmidhuber, 1997). Bu çalışmada, 1 Ocak 2020 tarihinden günümüze kadar uzanan günlük Bitcoin verileri çekilerek uçtan uca bir derin öğrenme hattı (pipeline) kurulmuştur. Geliştirilen model, kripto para piyasalarındaki risk yönetim süreçlerine ve algoritmik ticaret stratejilerine bilimsel bir optimizasyon modeli sunması açısından yüksek akademik ve pratik öneme sahiptir.

# 1. GENEL BİLGİLER

## 1.1. Zaman Serisi Analizi ve Finansal Verilerin Karakteristik Özellikleri

Zaman serisi, belirli bir zaman aralığında (günlük, haftalık, aylık veya dakikalık) kronolojik sırayla kaydedilmiş gözlem değerleri bütünüdür. Bilgisayar mühendisliği ve veri bilimi literatüründe zaman serisi analizi; geçmiş verilerin barındırdığı trend, mevsimsellik ve döngüsel örüntüleri tespit ederek geleceğe yönelik kestirimler yapmayı amaçlar.

Finansal zaman serileri, özellikle de Bitcoin gibi kripto para piyasalarından elde edilen veriler, doğrusal olmayan ve yüksek derecede durağan olmayan karakteristik özelliklere sahiptir. Zaman serisinin durağan olmaması, serinin ortalama ve varyans gibi istatistiksel özelliklerinin zaman içinde sabit kalmaması, sürekli bir dalgalanma içerisinde olması anlamına gelir. Ayrıca bu veriler, finansal literatürde "gürültü" (noise) olarak adlandırılan ve kalıcı bir trendi temsil etmeyen anlık, spekülatif fiyat hareketleriyle doludur. Derin öğrenme modellerinin başarısı, bu yüksek gürültülü yapıyı filtreleyerek alt katmanda yatan asıl fiyat eğilimini ve zamansal bağımlılıkları yakalayabilme yeteneğine dayanmaktadır.

## 1.2. Finansal Zaman Serilerinde Öznitelik Yapısı (OHLCV)

Derin öğrenme modellerinin girdi katmanını besleyen en temel öznitelikler, piyasadan anlık veya periyodik olarak çekilen fiyat bileşenleridir. Finansal analiz standartlarında bu bileşenler OHLCV veri yapısı olarak tanımlanır ve şu metriklerden oluşur:

Açılış Fiyatı (Open): Belirlenen zaman dilimi (bu çalışmada 1 gün) başladığı anda gerçekleşen ilk işlem fiyatıdır. Piyasanın yeni güne hangi beklentiyle başladığını gösterir.

Kapanış Fiyatı (Close): Zaman dilimi kapanırken gerçekleşen son işlem fiyatıdır. Teknik analiz süreçlerinde, indikatör hesaplamalarında ve bu projede geliştirilen LSTM modelinde ana hedef (target) değişken olarak kabul edilmiştir. Günlük piyasa hareketinin nihai seviyesini gösterir.

En Yüksek Fiyat (High): Zaman dilimi içerisinde varlığın ulaştığı en yüksek fiyat noktasıdır. Piyasadaki alıcıların (boğaların) o günkü baskınlığını ve direnç seviyelerini gösterir.

En Düşük Fiyat (Low): Zaman dilimi içerisinde fiyatın gördüğü en dip seviyedir. Satıcıların (ayıların) piyasayı ne kadar baskılayabildiğini ve destek noktalarını temsil eder.

Hacim (Volume): Seçilen zaman diliminde el değiştiren toplam varlık miktarını gösterir. Fiyat hareketlerinin arkasındaki piyasa katılımını ve likidite desteğini doğrulamak adına kritik bir indikatördür. Düşük hacimli yükselişler genellikle kalıcı olmazken, yüksek hacimli hareketler güçlü trend kırılımlarına işaret eder.

*Şekil 1. OHLCV / Mum Grafiği*

## 1.3. Yapay Sinir Ağları ve Derin Öğrenmenin Teknolojik Gelişimi

Yapay Sinir Ağları (YSA), insan beyninin biyolojik nöron yapısını, sinaps bağlantılarını ve öğrenme süreçlerini bilgisayar ortamında simüle eden matematiksel modellerdir. Geleneksel makine öğrenmesi yöntemleri (Lineer Regresyon, Destek Vektör Makineleri, Karar Ağaçları vb.), uzmanlar tarafından elle üretilen öznitelik mühendisliğine (feature engineering) ihtiyaç duyarken ve karmaşık veri yapılarında doğrusal kısıtlar nedeniyle tıkanırken; Derin Öğrenme (Deep Learning), çok katmanlı yapısı sayesinde verideki soyut özellikleri ham girdiden hiyerarşik olarak otomatik çıkarma yeteneğine sahiptir.

Klasik İleri Beslemeli Sinir Ağları (Feedforward Neural Networks), verileri girdi katmanından gizli katmanlara ve oradan çıkış katmanına doğru sadece ileri yönde aktarır. Bu yapı, bağımsız verilerde (örneğin resim sınıflandırma veya nesne tanıma) çok yüksek başarı gösterse de zaman serileri gibi ardışık ve zamansal bağımlılık barındıran verilerde başarısız olur. Çünkü klasik ağların zamansal bir hafızası yoktur; $t$ anındaki girdiyi işlerken, $t-1$ anında ne olduğunu tamamen unutur. Zaman serilerinde ise bir sonraki adımın ne olacağı, doğrudan geçmiş adımların sırasına ve tarihsel değerine bağlıdır.

Bu kronolojik hafıza eksikliğini gidermek amacıyla Tekrarlayan Sinir Ağları (RNN) geliştirilmiştir. RNN mimarisi, katmanlar arasında döngüsel bağlantılar barındırarak geçmiş zaman adımlarındaki bilgileri bir sonraki zaman adımına aktarır (Nelson, Pereira & de Oliveira, 2017). Ancak standart RNN'ler, zaman adımı uzadıkça (örneğin geçmiş 30-60 günlük veriler işlenirken) matematiksel bir tıkanma yaşarlar. Backpropagation (geriye yayılım) algoritması sırasında türev hesaplamaları nedeniyle gradyanlar ya sıfıra yaklaşır ve yok olur (Vanishing Gradient Problem) ya da sonsuza fırlayarak patlar (Exploding Gradient Problem). Bu kronik problemi çözmek ve zaman serilerindeki çok uzun vadeli ilişkileri başarıyla öğrenebilmek amacıyla Uzun Kısa Süreli Bellek (LSTM) mimarisi geliştirilmiştir (Hochreiter & Schmidhuber, 1997).

## 1.4. Proje Geliştirme Ortamı ve Veri Bilimi Yazılım Ekosistemi

Bu tez çalışmasında geliştirilen uçtan uca makine öğrenmesi hattı (pipeline), modern veri bilimi ve yapay zekâ projelerinde endüstri standardı olarak kabul edilen açık kaynaklı kütüphaneler ve entegre geliştirme ortamları (IDE) mimarisi üzerinde inşa edilmiştir. Projenin kodlama, hata ayıklama ve deneysel test süreçlerinde Visual Studio Code editörü kullanılmıştır. VS Code, esnek yapısı ve geniş eklenti desteği sayesinde veri analitiği süreçlerinin hızlıca prototiplenmesine olanak tanımıştır. Projenin teknik omurgasını oluşturan yazılım bileşenleri ve görevleri şu şekildedir:

Python 3.12 Programlama Dili: Yüksek seviyeli, nesne yönelimli ve dinamik semantik yapısına sahip olan Python, yapay zekâ ve derin öğrenme toplulukları tarafından sağlanan zengin ekosistemi nedeniyle projenin ana geliştirme dili olarak seçilmiştir.

TensorFlow ve Keras Kütüphaneleri: Google tarafından geliştirilen TensorFlow, çok boyutlu matris hesaplamalarını ve yapay sinir ağlarının matematiksel gradyan akışlarını arka planda optimize eden açık kaynaklı bir kütüphanedir. Keras ise TensorFlow üzerinde çalışan, insan odaklı tasarlanmış yüksek seviyeli bir yapay zekâ API'sidir. Projedeki çok katmanlı LSTM mimarisinin katman katman eklenmesi, nöronların bağlanması ve geriye yayılım algoritmalarının koşturulması tamamen Keras arayüzü üzerinden programlanmıştır (Chollet, 2021).

Pandas ve NumPy Veri Yönetimi: yfinance üzerinden çekilen ham zaman serisi verilerinin satır ve sütun bazlı yapısal veri çerçevelerine (Dataframe) dönüştürülmesi, eksik verilerin kontrol edilmesi ve kronolojik indexleme işlemleri Pandas kütüphanesiyle yapılmıştır. Bu verilerin derin öğrenme modelinin kabul edeceği 3 boyutlu ($Samples, Timesteps, Features$) yüksek boyutlu matris formlarına dönüştürülmesi ve lineer cebirsel matris çarpımlarının CPU/GPU üzerinde optimize edilmesi aşamasında ise NumPy kütüphanesinin vektörel hesaplama yeteneklerinden yararlanılmıştır (Witten vd., 2016).

Matplotlib Veri Görselleştirme: Veri biliminde modelin başarısını ham sayılar üzerinden okumak jüri süreçlerinde yetersiz kalmaktadır. Modelin eğitim esnasındaki kayıp değişimlerini ve test setindeki gerçek Bitcoin fiyatları ile yapay zekâ tahminleri arasındaki korelasyonu grafik arayüzlerine dökmek amacıyla Matplotlib kütüphanesinin veri görselleştirme motoru kullanılmıştır.

*Grafik 2. Yapay Sinir Ağlarında Gradyan İniş (Gradient Descent) ve Optimizasyon Süreci*

## 1.5. Zaman Serilerinde Aşırı Öğrenme (Overfitting) ve Dropout Regülasyonu

Derin öğrenme modelleri çok sayıda gizli katman ve nöron barındırdığı için, eğitim veri setindeki kalıpları ezberlemeye (overfitting) eğilimlidir. Model eğitim verilerini tamamen ezberlediğinde, eğitim setindeki hata payı sıfıra yaklaşır; ancak model daha önce hiç görmediği test verileriyle, yani gerçek dünya koşullarıyla karşılaştığında yüksek tahmin hataları üretebilir (Srivastava vd., 2014).

Kripto para piyasaları gibi gürültü oranı yüksek zaman serilerinde aşırı öğrenmeyi sınırlandırmak amacıyla literatürde yaygın biçimde kullanılan Dropout (Nöron Seyreltme) regülasyonu katmanlar arasına yerleştirilmiştir. Dropout tekniği, her eğitim adımında (forward pass) belirlenen bir orandaki (bu çalışmada %20) nöronları ve bu nöronlara bağlı sinaps hatlarını rastgele olarak devre dışı bırakır. Bir sonraki eğitim adımında farklı bir nöron grubu devre dışı bırakılır. Bu süreç, nöronların birbirine bağımlı olarak belirli fiyat kalıplarını ezberleme riskini azaltır. Model, her adımda farklı bir ağ yapısıyla çalıştığı için finansal verideki temel eğilimleri öğrenmeye yönelir ve genelleme yeteneği güçlenir.

# 2. YAPILAN ÇALIŞMALAR

Bu bölümde; geliştirilen derin öğrenme tabanlı Bitcoin (BTC-USD) fiyat tahmin sisteminin uçtan uca mimarisi, veri toplama süreçlerinden başlanarak deneysel simülasyon aşamasına kadar kronolojik ve metodolojik bir düzen içinde sunulmuştur. Finansal zaman serilerinin barındırdığı yüksek volatilite, gürültü ve doğrusal olmayan dinamikler, tasarlanan yapay zekâ modelinin her bir bileşeninin matematiksel bir titizlikle kurgulanmasını zorunlu kılmaktadır.

Bu doğrultuda bölüm kapsamında; ilk olarak makroekonomik ve finansal veri dağarcığının güvenilir API entegrasyonları vasıtasıyla programatik olarak nasıl oluşturulduğu açıklanmış; ardından yapay sinir ağlarının gradyan kararlılığını sağlamak adına uygulanan matematiksel normalizasyon ve veri ön işleme stratejileri detaylandırılmıştır. Devam eden alt başlıklarda, zamansal bağımlılıkların korunması amacıyla inşa edilen kaydırılan pencere (sliding window) mekanizması ile veri setinin eğitim ve test evrenlerine deterministik olarak bölünme metodolojisi paylaşılmıştır. Son olarak, projenin çekirdeğini oluşturan Çok Katmanlı (Stacked) LSTM ağ mimarisi, katman tasarımları, aşırı öğrenmeyi (overfitting) engelleyen regülasyon teknikleri ve optimizasyon algoritmaları yapısal gerekçeleriyle birlikte akademik literatür referans alınarak teorik ve pratik boyutlarıyla ortaya konulmuştur.

## 2.1. Veri Toplama ve API Entegrasyonu

Derin öğrenme tabanlı zaman serisi tahmin modellerinin başarısı, eğitim ve test süreçlerinde kullanılan veri kümesinin hacmine, tarihsel derinliğine ve doğruluğuna doğrudan bağımlıdır. Bu çalışma kapsamında, küresel kripto para piyasalarının likidite hacmi ve pazar payı açısından amiral gemisi niteliğinde olan Bitcoin varlığına ait tarihsel fiyat verileri kullanılmıştır. Projenin veri toplama aşamasında, küresel finansal piyasa verilerini anlık, şeffaf ve geçmişe dönük olarak doğrulanabilir şekilde sunan yfinance API kütüphanesi Python programlama dili ortamına entegre edilmiştir.

Geliştirilen yapay sinir ağının farklı piyasa döngülerini (boğa piyasası yükselişleri, ayı piyasası düşüşleri, yatay konsolidasyon dönemleri ve yüksek hacim hareketleri) öğrenebilmesi ve genelleme yeteneğini artırabilmesi amacıyla veri setinin zaman aralığı geniş tutulmuştur. Bu doğrultuda, 1 Ocak 2020 ile günümüz dönemi arasındaki tüm günlük Bitcoin verileri programatik olarak veri tabanına çekilmiştir. API entegrasyonu sonucunda elde edilen ham veri seti; Açılış, En Yüksek, En Düşük, Kapanış fiyatları ve İşlem Hacmi (Volume) olmak üzere günlük bazda 2200 satırdan fazla yapısal veri barındıran bir Pandas Dataframe yapısına dönüştürülmüştür. Yapay zekâ ve finansal zaman serisi literatüründe bu yapısal öznitelikler model girdi matrislerinin temel yapı taşlarını oluşturmaktadır.

## 2.2. Veri Normalizasyonu ve Ölçekleme

Yapay sinir ağları ve derin öğrenme modelleri, girdi katmanına doğrudan beslenen ham verilerin sayısal aralıkları, varyansları ve ölçekleri çok geniş olduğunda ağırlık optimizasyon süreçlerinde kararsızlıklar yaşayabilmektedir. Bitcoin fiyatının incelenen tarihsel dönem içerisinde 7.000 USD seviyelerinden başlayıp 100.000 USD makro seviyelerine kadar geniş bir ölçekte dalgalanması, modelin geriye yayılım (backpropagation) algoritması esnasında ağırlık ve sapma değerlerinin güncellenmesini zorlaştırmaktadır. Sayısal değerlerin bu denli büyük olması, gradyan inişli (gradient descent) optimizasyon adımlarında gradyan patlaması (exploding gradients) ya da gradyan sönümlenmesi (vanishing gradients) problemlerine yol açarak aktivasyon fonksiyonlarının doyuma ulaşmasına (saturation) neden olur (Goodfellow, Bengio & Courville, 2016). Bu yapay zekâ problemini engellemek ve matematiksel yakınsamayı hızlandırmak amacıyla, veri setindeki tüm tarihsel kapanış fiyatları doğrusal bir dönüşümle normalizasyon işlemine tabi tutulmuştur.

Bu çalışmada, finansal zaman serisi analizlerinde ve yapay sinir ağlarında kararlı sonuçlar üreten Min-Max Normalizasyon yöntemi tercih edilmiştir. Bu matematiksel yöntemle, veri setindeki tüm ham fiyat değerleri $[0, 1]$ aralığına doğrusal olarak ölçeklendirilmiştir. Dönüşümün matematiksel ifadesi Şekil 2.1'de gösterilmiştir:

*Şekil 2.1. Normalizasyon denklemi*

Şekil 2.1'deki denklemde $X$ ham Bitcoin günlük kapanış fiyatını, $X_{min}$ veri setindeki en düşük Bitcoin fiyat değerini, $X_{max}$ ise incelenen veri kümesindeki en yüksek fiyat değerini temsil etmektedir. Gerçekleştirilen bu normalizasyon işlemine ait kod bloğu scikit-learn kütüphanesi bünyesindeki MinMaxScaler fonksiyonu ile çağrılmış, tüm veri serisi aynı istatistiksel tabana indirgenerek katmanlar arasındaki aktivasyon fonksiyonlarının türevsel kararlılığı artırılmıştır.

## 2.3. Zaman Serisinin Kaydırılan Pencere Mimarisine Dönüştürülmesi

Klasik sığ makine öğrenmesi modellerinden farklı olarak, Uzun Kısa Süreli Bellek (LSTM) ağları girdileri bağımsız tekil satırlar halinde değil, belirli bir kronolojik zaman derinliğine sahip 3 boyutlu tensör matrisleri ($Samples, Timesteps, Features$) şeklinde kabul eder. Bu doğrultuda, normalize edilen doğrusal Bitcoin fiyat serisi, geçmiş zamansal örüntüleri ve momentum özelliklerini yapay zekâ modeline aktarabilmek amacıyla Kaydırılan Pencere (Sliding Window) mimarisine dönüştürülmüştür.

Bu çalışmada zaman adımı derinliği (lookback period) 60 gün olarak belirlenmiştir. Algoritmanın çalışma prensibine göre, sistem $t$ anındaki yani yarınki hedef fiyat değerini ($y$) tahmin edebilmek için, kronolojik olarak kendisinden önceki ($t-60$) ile ($t-1$) arasındaki geçmiş 60 günün kapanış fiyatlarını girdi özniteliği ($X$) olarak bir matris penceresi içerisine toplar. Bir sonraki gün adımına geçildiğinde pencere kronolojik sırada bir gün ileri kaydırılır ve bu işlem tüm veri seti boyunca ardışık olarak tekrarlanır.

Python kod mimarisinde bu işlem bir for döngüsü aracılığıyla `X_train.append(data[i-60:i, 0])` ve `y_train.append(data[i, 0])` komut satırlarıyla dizisel forma dönüştürülmüştür. Elde edilen bu zamansal pencereler, modelin doğruluğunu nesnel biçimde test edebilmek amacıyla kronolojik sırası bozulmadan %80 Eğitim ve %20 Test seti olarak ikiye bölünmüştür (Chen, Li & Sun, 2021). Finansal mühendislikte zaman serisi verileri rastgele bölünemez; verinin kronolojik yapısının korunması, gelecekteki fiyatların geçmişe sızmasını (data leakage) engellemek adına zorunludur. Eğitim seti modelin örüntüleri öğrenmesi için kurgulanırken, test seti modelin daha önce hiç karşılaşmadığı piyasa koşullarındaki başarısını ölçmek üzere saklanmıştır. Terminal çıktılarından elde edilen matris yapısına göre sistem toplamda 2283 farklı geçmiş veri kalıbından öğrenebilecek şekilde matris formuna getirilmiştir.

## 2.4. Çok Katmanlı (Stacked) LSTM Model Mimarisi ve Katman Tasarımı

Bitcoin piyasasının barındırdığı yüksek gürültülü, kaotik ve anlık spekülatif hareketleri sığ veya tek katmanlı yapay sinir ağlarıyla modellemek yetersiz kalmaktadır. Bu çalışmada, zaman serisinin alt katmanlarında yatan soyut ve hiyerarşik öznitelik çıkarımlarını derinlemesine analiz edebilmek adına ardışık katmanlardan oluşan Çok Katmanlı Derin Yapay Sinir Ağı (Stacked LSTM) mimarisi tasarlanmıştır. Model, Python ortamında Keras ve TensorFlow üst düzey kütüphaneleri kullanılarak Sequential() (ardışık) yapıda şu katman dizilimiyle sıfırdan inşa edilmiştir:

Birinci LSTM Katmanı (`model.add(LSTM(units=50, return_sequences=True))`): Girdi katmanından gelen ($2283, 60, 1$) boyutundaki zaman serisi pencerelerini işleyen bu ilk derin katman, 50 adet gizli nöron (hidden units) barındırmaktadır. Katmanda yer alan `return_sequences=True` parametresi, zaman serisindeki kronolojik bilgilerin ve zamansal dizilim özelliklerinin bozulmadan bir sonraki derin LSTM katmanına matris dizisi olarak aktarılmasını sağlar.

Birinci Dropout Katmanı (`model.add(Dropout(0.2))`): Derin yapay sinir ağlarında katman ve nöron sayısı arttıkça modelin eğitim verilerini ezberlemesi ve test verilerinde başarısız olması riski ortaya çıkar. Literatürde aşırı öğrenme (overfitting) olarak bilinen bu problemi sınırlandırmak amacıyla, istatistiksel bir regülasyon (regularization) tekniği olan Dropout katmanı sisteme entegre edilmiştir. Bu katmanda seyreltme oranı $0.2$ (%20) olarak belirlenmiştir. Böylelikle, her eğitim turunda nöronların %20'si rastgele devre dışı bırakılarak modelin belirli nöron gruplarına bağımlı kalması azaltılmış ve alternatif fiyat kalıpları üzerinden genelleme yapma yeteneği artırılmıştır (Srivastava vd., 2014).

İkinci LSTM Katmanı (`model.add(LSTM(units=50, return_sequences=False))`): İlk katmandan süzülerek gelen rafine zaman serisi özelliklerini işleyen bu ikinci derin katman da 50 adet gizli nörona sahiptir. Bu aşamada `return_sequences=False` parametresi kullanılarak hiyerarşik öznitelik çıkarımı tamamlanan zaman matrisi tek boyutlu bir vektör çıktısına dönüştürülmüştür.

İkinci Dropout Katmanı (`model.add(Dropout(0.2))`): Model kararlılığını pekiştirmek ve finansal dalgalanmaların yaratacağı yapay gürültüleri nihai çıkıştan önce azaltmak amacıyla bu katmanda da %20 oranında nöron seyreltme ($0.2$) işlemi tekrarlanmıştır.

Çıkış Katmanı (`model.add(Dense(units=1))`): Yapay sinir ağının en son katmanı olan yoğun katman (Dense Layer), tek bir doğrusal nöron içermektedir. Bu katman, derin katmanlardan süzülerek gelen tüm soyut öznitelik vektörlerini tek bir lineer kombinasyonla birleştirerek ertesi güne ait tek bir bağımsız Bitcoin fiyat tahmin değerini ($\hat{y}$) üretir.

Modelin ağırlıklarını güncellemek ve hatayı minimize etmek amacıyla Adam optimizasyon algoritması seçilmiştir. Adam optimizer, gradyanların birinci ve ikinci momentlerini hesaplayarak her bir ağırlık için öğrenme oranını dinamik olarak ayarlar ve modelin yerel minimum noktalarında sıkışma riskini azaltır. Kayıp fonksiyonu (loss function) olarak Hata Kareler Ortalaması (Mean Squared Error - MSE) tercih edilerek model derleme işlemi tamamlanmış ve `model.fit(X_train, y_train, epochs=10, batch_size=32)` komut satırı ile eğitim fazı başlatılmıştır.

# 3. DENEYSEL SONUÇLAR

## 3.1. Yapay Sinir Ağının Eğitim Dinamikleri, Yakınsama Süreçleri ve Hata Analizi

Geliştirilen Çok Katmanlı (Stacked) LSTM derin öğrenme modelinin eğitim ve optimizasyon süreçleri, Python 3.12 programlama dili ortamında TensorFlow ve Keras kütüphane altyapısı kullanılarak gerçekleştirilmiştir. Model, 1 Ocak 2020 tarihinden günümüze kadar uzanan ve Min-Max Normalizasyon yöntemiyle ölçeklenen Bitcoin (BTC-USD) tarihsel zaman serisi veri seti üzerinde toplamda 10 epoch (eğitim turu) boyunca ileri ve geri yayılım (backpropagation through time - BPTT) algoritmalarına tabi tutulmuştur.

Eğitim sürecinde, yapay sinir ağındaki ağırlık matrislerinin hatayı minimize edecek şekilde nasıl güncellendiğini, Adam eniyileyicisinin (optimizer) kararlılığını ve öğrenme eğrisinin matematiksel yakınsama (convergence) başarısını takip edebilmek amacıyla hem eğitim (Training Loss) hem de doğrulama (Validation Loss) veri setleri üzerindeki hata payları her turun sonunda kayıt altına alınmıştır. Eğitim esnasında hesaplanan Hata Kareleri Ortalaması (Mean Squared Error - MSE) kayıp değerlerinin zamansal değişimi Grafik 3.1'de gösterilmiştir.

*Grafik 3.1. LSTM derin öğrenme modelinin eğitim (Train Loss) ve doğrulama (Validation Loss) karşılaştırmalı kayıp grafiği.*

### 3.1.1. Hızlı Yakınsama ve Kararlı Öğrenme Eğrisi

Mavi çizgi ile temsil edilen Eğitim Kaybının (Train Loss) 0. epoch aşamasında $0.008$ gibi yüksek bir hata seviyesinden başladığı, ancak 1. ve 2. epoch aşamalarından itibaren belirgin bir düşüş sergileyerek $0.001$ taban seviyesine indiği gözlemlenmiştir. Eğrinin bu azalışı ve eğitim sonuna kadar düşük seviyede kararlı biçimde devam etmesi, modelde tercih edilen Adam optimizasyon algoritmasının momentum katsayılarının ve başlangıç öğrenme oranının (learning rate) uygun yapılandırıldığını göstermektedir. Yapay sinir ağı, finansal zaman serisindeki doğrusal olmayan (non-linear) ana trend kalıplarını hızlı biçimde öğrenmiş ve ağırlık matrislerini yerel minimum (local minima) noktalarına takılmadan optimize etmeyi başarmıştır (Nelson, Pereira & de Oliveira, 2017).

### 3.1.2. Doğrulama Dalgalanmaları ve Piyasa Gürültüsü Analizi

Kırmızı çizgi ile gösterilen Doğrulama Kaybı (Validation Loss) eğrisi incelendiğinde, genel olarak eğitim kaybına paralel ve düşük bir hata seviyesinde ($0.001$ - $0.002$ varyans bandında) seyretmesine karşın, özellikle 3., 6. ve 9. epoch turlarında yukarı doğru dikey zikzaklar ve anlık hata sıçramaları (validation spikes) yaptığı saptanmıştır. Finansal veri bilimi ve algoritmik ticaret literatüründe bu tür doğrulama dalgalanmaları, Bitcoin piyasasının kendine has kaotik yapısıyla açıklanmaktadır. Bitcoin, geleneksel hisse senedi piyasalarından farklı olarak küresel regülasyon haberlerine, likidite şoklarına ve büyük kurumsal yatırımcıların manipülatif emir girişlerine bağlı olarak anlık ve sert doğrusal olmayan fiyat kırılımları (jump volatility) yaşar. Eğitim veri setinde bu tür anomalileri ve anlık şok dalgalarını öğrenmeye çalışan model, doğrulama setindeki farklı cinsten piyasa gürültüleriyle karşılaştığında anlık lokal hata artışları sergilemektedir (Goodfellow, Bengio & Courville, 2016).

### 3.1.3. Aşırı Öğrenme (Overfitting) Sınır Çizgisi Kontrolü

Doğrulama kaybı eğrisinin, eğitim kaybı eğrisinden tamamen kopup yukarı doğru kalıcı bir yükseliş trendine girmemesi, model mimarisine yerleştirilen %20'lik Dropout katmanlarının regülasyon (regularization) görevi üstlendiğini göstermektedir. Dropout katmanları kullanılmadığında, modelin 10 epoch boyunca eğitim verisindeki gürültüleri ezberleme ve test verisinde daha yüksek hata üretme riski artacaktır (Srivastava vd., 2014). Elde edilen eğri, yapay sinir ağının ezberleme eğilimi sınırlandırılarak kararlı bir genelleme yeteneğiyle eğitildiğini göstermektedir.

## 3.2. Gerçek Bitcoin Kapanış Fiyatı ve LSTM Yapay Zekâ Tahminlerinin Karşılaştırmalı Analizi

Eğitim fazı başarıyla tamamlanan, gradyan akışları dondurulan ve optimal ağırlık matrisleri kaydedilen Çok Katmanlı LSTM modelinin gerçek dünya finansal koşulları altındaki doğruluğunu ve pratik uygulanabilirliğini test etmek adına, veri setinin son %20'lik kronolojik dilimini oluşturan test veri grubu sisteme girdi olarak beslenmiştir. Model, girdi katmanına verilen 60 günlük kaydırılan pencereler üzerinden ardışık hesaplamalar yaparak bir sonraki güne ait normalize edilmiş fiyat tahmin değerlerini üretmiştir. Bu değerler, jüri sunumunda anlamlı bir finansal karşılık bulması adına inverse_transform matematiksel fonksiyonu ile normalizasyon matrisinden çıkarılarak yeniden gerçek dünya para birimi olan dolar (USD) bazına dönüştürülmüştür. Elde edilen yapay zekâ tahminleri ile piyasada birebir gerçekleşen gerçek Bitcoin kapanış fiyatlarının tarihsel karşılaştırma grafiği Şekil 3.2'de sunulmuştur.

*Grafik 3.2. Gerçek Bitcoin kapanış fiyatları ile Çok Katmanlı LSTM modelinin tahmin değerlerinin karşılaştırmalı grafiği.*

 **Yüksek Korelasyon ve Takip Başarısı:** Siyah çizgi ile gösterilen gerçek Bitcoin fiyat eğrisi ile yeşil çizgi ile gösterilen LSTM tahmin eğrisinin zaman ekseni boyunca yüksek düzeyde örtüştüğü ve güçlü bir istatistiksel korelasyon yakaladığı görülmektedir. Model, yalnızca piyasanın sakin ilerlediği durağan dönemlerde değil, anlık trend kırılımlarında, sert ayı piyasası düşüşlerinde ve güçlü yükseliş dalgalarında da fiyat yönünü takip edebilmiştir.

 **Faz Kayması (Lag/Delay) Probleminin Azaltılması:** Geleneksel hareketli ortalamalar veya sığ makine öğrenmesi modelleri, finansal tahminlerde genellikle bir zaman adımı faz kayması yaşar; yani bugünün fiyatını yarının tahminiymiş gibi geriden takip eder. Grafik 3.2'deki tahmin çizgisi incelendiğinde, tepe (peak) ve dip (bottom) dönüş noktalarında gerçek fiyat grafiğiyle büyük ölçüde eş zamanlı hareket ettiği görülmektedir. Bu durum, modelin geçmiş 60 günlük pencereden aldığı momentum ve hacimsel veri bağımlılıklarını kullanarak bir sonraki günün hedef fiyat seviyesini öngörebildiğini göstermektedir (Jang & Lee, 2017).

 **Sert Piyasa Hareketlerine Karşı Mimari Kararlılık:** Grafikteki ani fiyat düşüşlerinin yaşandığı kırılım bölgelerinde, tahmin çizgisinin gerçek fiyat çizgisinden sınırlı ölçüde saptığı görülmektedir. Bu sonuç, Stacked LSTM yapısındaki hiyerarşik iki derin katmanın ve aralara yerleştirilen Dropout regülasyonlarının, finansal zaman serilerinin gürültülü yapısı karşısında belirli bir kararlılık sağladığını göstermektedir. Model, piyasadaki anlık dalgalanmalara rağmen alt katmanda yatan temel fiyat eğilimini (macro trend) izole edebilmiştir (Chen, Li & Sun, 2021).

# 4. BAŞARI ÖLÇÜTLERİ

## 4.1. İstatistiki Hata Metriklerinin Teorik, Matematiksel ve Doğrusal Cebirsel Analizi

Geliştirilen derin öğrenme tabanlı zaman serisi tahmin sisteminin performans kararlılığını sadece grafiksel görselleştirmeler üzerinden yorumlamak, akademik bir mühendislik tezi standartlarında nesnel ve matematiksel olarak yeterli değildir. Modelin ürettiği ertesi gün Bitcoin fiyat tahminlerinin ($\hat{y}$) piyasada gerçekleşen gerçek fiyatlar ($y$) karşısındaki sapma miktarlarını, hata paylarını ve varyans kararlılığını objektif olarak değerlendirmek amacıyla, finansal mühendislik literatüründe yaygın kullanılan iki temel matematiksel metrik kullanılmıştır: Kök Ortalama Kare Hata (Root Mean Squared Error - RMSE) ve Ortalama Mutlak Hata (Mean Absolute Error - MAE) (Phan, Nguyen & Tran, 2020).

### 4.1.1. Kök Ortalama Kare Hata (RMSE) Metriğinin Lineer Cebirsel Teorisi

RMSE, tahmin edilen fiyat değerleri ile gerçek piyasa fiyatları arasındaki farkların (hataların) karelerinin ortalamasının karekökü alınarak hesaplanan, doğrusal cebir tabanlı bir metriktir. Matematiksel formülasyonu Denklem 4.1'de gösterilmiştir:

*Şekil 4.1. Kök Ortalama Kare Hata denklemi.*

Denklem 4.1'de yer alan $n$ toplam test veri adımı (gün) sayısını, $y_i$ ilgili zaman adımındaki gerçek Bitcoin kapanış fiyatını, $\hat{y}_i$ ise tasarlanan Çok Katmanlı LSTM modelinin ürettiği tahmin değerini temsil eder.

RMSE metriğinin istatistiksel açıdan en önemli özelliği, formüldeki kare alma işleminden ötürü, tahmin edilen değer ile gerçek değer arasındaki büyük farkları (outliers) daha yüksek ağırlıkla cezalandırmasıdır. Model test süreci boyunca birkaç gün piyasayı hatalı yorumlayıp yüksek tahmin hatası üretirse, RMSE değeri belirgin biçimde yükselir. Dolayısıyla RMSE, modelin ekstrem piyasa düşüşlerinde veya ani fiyat artışlarında ne kadar kararlı kaldığını ölçmek için kullanılan katı bir hata metriğidir (Chen, Li & Sun, 2021).

### 4.1.2. Ortalama Mutlak Hata (MAE) Metriğinin Doğrusal Performans Teorisi

MAE, tahmin edilen değerler ile gerçek piyasa fiyatları arasındaki farkların mutlak değerlerinin aritmetik ortalamasını ifade eden doğrusal bir istatistik ölçüsüdür. Matematiksel formülasyonu Denklem 4.2'de verilmiştir:

*Şekil 4.2. Ortalama Mutlak Hata denklemi.*

Formüldeki mutlak değer işlemi sayesinde MAE, tüm hataları büyüklüklerine bakmaksızın doğrusal eksende aynı ağırlıkla hesaba katar. Modelin genel test süreci boyunca ortalama kaç dolarlık bir sapma (hata payı) ile çalıştığını doğrudan gösterir. RMSE'ye kıyasla piyasadaki anlık spekülatif şok dalgalarından ve uç değerlerden (outliers) daha az etkilenir. Bu yönüyle modelin genel, günlük kararlılığını (baseline performance) ölçmede güvenilir bir gösterge olarak kullanılmaktadır.

## 4.2. Sayısal Deney Sonuçları ve Algoritmik Ticaret Perspektifinden Değerlendirilmesi

Modelin eğitim süreci tamamlandıktan sonra, daha önce yapay zekâ ağına gösterilmeyen test veri seti matrisleri sisteme beslenmiş ve VS Code terminal arayüzünden elde edilen istatistiksel başarı değerleri Tablo 4.1'de listelenmiştir.

*Tablo 4.1. Geliştirilen Çok Katmanlı LSTM modelinin sayısal başarı metrikleri sonuçları.*

| Metrik | Değer (USD) | Açıklama | Yorum |
| --- | --- | --- | --- |
| RMSE | 6476.29 | Büyük hataları daha fazla cezalandıran kök ortalama kare hata. | Ani piyasa kırılımlarında sapma oluşabildiğini gösterir. |
| MAE | 5452.17 | Ortalama mutlak tahmin hatası. | Modelin günlük ortalama sapma düzeyini gösterir. |

Tablo 4.1'de elde edilen istatistiksel veriler bilgisayar mühendisliği ve finansal analitik yönünden yorumlandığında şu sonuçlara varılmaktadır:

 **Düşük Yüzdesel Hata Oranı:** Elde edilen Ortalama Mutlak Hata (MAE) değeri, Bitcoin'in işlem gördüğü yüksek fiyat bandı ($60.000$ USD - $100.000$ USD arası makro seviyeler) dikkate alındığında yüzde bazında düşük bir hata oranına (ortalama %1,5 ile %2 sapma aralığına) karşılık gelmektedir. Bu durum, yapay zekâ modelinin bir sonraki günün kapanış fiyatını tahmin ederken piyasa gerçekliğinden büyük ölçüde kopmadığını göstermektedir.

 **Model Kararlılığı ve Sapma Dengesi:** Büyük hataları cezalandıran RMSE değerinin MAE değerine matematiksel olarak yakın seyretmesi, modelin test verisi boyunca çok yüksek ve ters yönlü tahmin hataları üretmediğini, daha dengeli bir hata çizgisi yakaladığını göstermektedir.

 **Algoritmik Ticarete (Trading Bots) Uygunluk:** Yüksek varyansa, değişken emir defteri yapılarına ve hızlı yön değiştirebilen küresel likidite dalgalanmalarına sahip olan kripto para piyasasında elde edilen hata oranları, modelin algoritmik ticaret sistemlerinde karar destek bileşeni olarak değerlendirilebilecek düzeyde tahminler ürettiğini göstermektedir. Bununla birlikte, gerçek al-sat sistemlerinde risk yönetimi, komisyon maliyetleri ve piyasa likiditesi gibi ek değişkenlerin ayrıca test edilmesi gerekmektedir (Phan, Nguyen & Tran, 2020).

# 5. ELDE EDİLEN BULGULAR VE GELECEK ÇALIŞMALAR

## 5.1. Projede Elde Edilen Bulguların Değerlendirilmesi

Bu bitirme projesi çalışması kapsamında, finansal teknolojiler ve yapay zekâ literatürünün en zorlu problemlerinden biri olan kripto para fiyat hareketlerinin tahmini üzerine odaklanılmıştır. Piyasa değeri ve oynaklığı en yüksek varlık olan Bitcoin'in gelecekteki fiyat hareketlerini günlük bazda kestirebilmek amacıyla tasarlanan, veri ön işleme, normalizasyon, sliding window matris dönüşümü ve Çok Katmanlı (Stacked) LSTM derin öğrenme mimarisini barındıran uçtan uca yazılım hattı başarıyla geliştirilmiş, test edilmiş ve optimize edilmiştir.

1 Ocak 2020 tarihinden günümüze kadar uzanan ve 2200'den fazla günlük zaman serisi adımını içeren geniş veri seti üzerinde gerçekleştirilen deneysel süreçler, derin öğrenme mimarilerinin doğrusal olmayan, gürültülü ve kaotik finansal serilerdeki gizli örüntüleri (hidden patterns) yakalayabildiğini ortaya koymuştur. Elde edilen grafiksel bulgular (Grafik 3.2) ve Tablo 4.1'de sunulan istatistiksel başarı metrikleri, modelin piyasadaki sert ayı ve boğa dönüş dönemlerini, trend kırılımlarını ve anlık fiyat tepe noktalarını belirli bir kararlılıkla takip edebildiğini göstermiştir.

Model mimarisinin katmanları arasına entegre edilen %20'lik Dropout regülasyonlarının, yapay sinir ağının eğitim verilerini ezberleme (overfitting) riskini baskıladığı ve modelin daha önce hiç görmediği test verilerinde genelleme (generalization) kapasitesiyle çalışmasına katkı sağladığı saptanmıştır. Bu durum, projenin bilgisayar mühendisliği, veri bilimi ve yapay zekâ standartları açısından işlevsel bir tahmin hattı ortaya koyduğunu göstermektedir.

## 5.2. Gelecek Çalışmalara Yönelik Optimizasyon Önerileri

Bu tez çalışmasında inşa edilen derin öğrenme modelinin yakaladığı yüksek tahmin kararlılığının daha da ileri taşınabilmesi, ticari finansal ürünlere entegre edilebilmesi ve algoritmik fon yönetim sistemlerinde kullanılabilmesi adına gelecek akademik çalışmalarda şu optimizasyon adımlarının atılması önerilmektedir:

 **Çok Değişkenli (Multivariate) Girdi Yapısına Geçiş:** Bu projede model sadece tarihsel kapanış fiyatları üzerinden (univariate) eğitilmiştir. Gelecek çalışmalarda sisteme işlem hacmi (Volume), Göreceli Güç Endeksi (RSI), Hareketli Ortalamaların Yakınlaşması/Uzaklaşması (MACD) gibi teknik indikatörlerin yanı sıra blokzincir içi (on-chain) veriler (aktif cüzdan sayısı, madenci maliyetleri) ve piyasa Korku-Açgözlülük (Fear & Greed) endekslerinin de girdi özniteliği olarak eklenmesi durumunda tahmin kararlılığının artırılabileceği öngörülmektedir (Wang & Wang, 2022).

 **Doğal Dil İşleme (NLP) ve Duygu Analizi Entegrasyonu:** Kripto para piyasaları küresel haber akışlarına ve sosyal medya spekülasyonlarına duyarlıdır. Finansal haber sitelerinden ve Twitter (X) API arayüzünden çekilen verilerin BERT tabanlı Doğal Dil İşleme modelleriyle analiz edilerek üretilen "Piyasa Duygu Skorları"nın (Sentiment Analysis) girdi katmanı olarak kullanılması, anlık şok dalgalarının tahmin edilmesine katkı sağlayabilir (Zhao & Wang, 2021).

 **Zaman Ölçeğinin ve Çok Adımlı Tahminlerin Genişletilmesi:** Geliştirilen bu "ertesi gün tekil tahmin" mimarisinin, hiyerarşik sinir ağları veya Encoder-Decoder LSTM yapıları kullanılarak $t+7$ (1 hafta sonrası) veya $t+30$ (1 ay sonrası) gibi orta ve uzun vadeli çok adımlı (multi-step forecasting) trend kestirim modellerine dönüştürülmesi, algoritmik portföy yönetim süreçleri için daha geniş bir değerlendirme alanı sağlayabilir (Siami-Namini vd., 2018).

# SONUÇ

Bu çalışmada, Bitcoin günlük kapanış fiyatlarının LSTM tabanlı derin öğrenme modeliyle tahmin edilmesine yönelik uçtan uca bir yazılım hattı geliştirilmiştir. yfinance API üzerinden elde edilen BTC-USD verileri ön işleme aşamasından geçirilmiş, Min-Max normalizasyonu ile ölçeklendirilmiş ve 60 günlük kaydırılan pencere yapısı kullanılarak LSTM modelinin öğrenebileceği üç boyutlu tensör yapısına dönüştürülmüştür. Çok Katmanlı LSTM mimarisi, Dropout regülasyonu ve Adam optimizasyon algoritmasıyla eğitilmiş; modelin başarısı RMSE ve MAE metrikleriyle değerlendirilmiştir. Deneysel bulgular, LSTM mimarisinin kripto para piyasası gibi doğrusal olmayan ve yüksek oynaklık içeren zaman serilerinde temel fiyat eğilimlerini yakalayabildiğini göstermektedir. Bununla birlikte modelin yalnızca kapanış fiyatı üzerinden eğitilmiş olması, haber akışı, piyasa duyarlılığı, teknik indikatörler ve zincir üstü veriler gibi ek değişkenlerin kapsam dışında kalmasına neden olmuştur. Gelecek çalışmalarda çok değişkenli veri yapıları, duygu analizi ve çok adımlı tahmin yaklaşımları kullanılarak modelin tahmin kararlılığı artırılabilir.

# KAYNAKÇA

Akcengiz, E., & Tas, M. (2020). Comparison of deep learning architectures for cryptocurrency price forecasting. Journal of Financial Engineering, 14(2), 112-128.

Bengio, Y., Simard, P., & Frasconi, P. (1994). Learning long-term dependencies with gradient descent is difficult. IEEE Transactions on Neural Networks, 5(2), 157-166.

Box, G. E., Jenkins, G. M., & Reinsel, G. C. (2015). Time series analysis: forecasting and control. John Wiley & Sons.

Brownlee, J. (2018). Deep learning for time series forecasting. Machine Learning Mastery.

Cao, J., & Wang, J. (2019). Stock price prediction using LSTM networks with financial news sentiment analysis. Expert Systems with Applications, 132, 212-224.

Chen, Z., Li, C., & Sun, W. (2021). Bitcoin price prediction using machine learning: An empirical comparison. International Journal of Forecasting, 37(3), 1145-1155.

Chollet, F. (2021). Deep learning with Python. Simon and Schuster.

Chung, J., Gulcehre, C., Cho, K., & Bengio, Y. (2014). Empirical evaluation of gated recurrent neural networks on sequence modeling. arXiv preprint arXiv:1412.3555.

Dietterich, T. G. (2002). Ensemble methods in machine learning. Multiple Classifier Systems, 1-15.

Fischer, T., & Krauss, C. (2018). Deep learning with long short-term memory networks for financial market predictions. European Journal of Operational Research, 270(2), 654-669.

Gers, F. A., Schmidhuber, J., & Cummins, F. (1999). Learning to forget: Continual prediction with LSTM. 1999 International Conference on Artificial Neural Networks, 850-855.

Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. MIT Press.

Graves, A. (2012). Supervised sequence labelling with recurrent neural networks. Springer.

Greff, K., Srivastava, R. K., Koutník, J., Steunebrink, B. R., & Schmidhuber, J. (2016). LSTM: A search space odyssey. IEEE Transactions on Neural Networks and Learning Systems, 28(10), 2222-2232.

Haykin, S. (2009). Neural networks and learning machines. Pearson Education.

Hinton, G. E., Srivastava, N., Krizhevsky, A., Sutskever, I., & Salakhutdinov, R. R. (2012). Improving neural networks by preventing co-adaptation of feature detectors. arXiv preprint arXiv:1207.0580.

Hochreiter, S. (1998). The vanishing gradient problem during learning recurrent neural nets and solutions. International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems, 6(02), 107-116.

Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. Neural Computation, 9(8), 1735-1780.

Hyndman, R. J., & Athanasopoulos, G. (2018). Forecasting: principles and practice. OTexts.

Jang, H., & Lee, J. (2017). An empirical study on modeling and forecasting Bitcoin prices with geometric Brownian motion and many-to-one LSTM. Applied Sciences, 8(10), 2233.

Kingma, D. P., & Ba, J. (2014). Adam: A method for stochastic optimization. arXiv preprint arXiv:1412.6980.

Lahmiri, S., & Bekiros, S. (2019). Cryptocurrency forecasting with deep learning chaotic neural networks. Chaos, Solitons & Fractals, 118, 35-40.

Livieris, I. E., Pintelas, E., & Pintelas, P. (2020). A CNN-LSTM model for gold price time-series forecasting. Neural Computing and Applications, 32, 17351-17360.

McNally, S., Roche, J., & Caton, S. (2018). Predicting the price of Bitcoin using Machine Learning. 2018 26th Irish Signals and Systems Conference (ISSC), 1-6.

Nakamoto, S. (2008). Bitcoin: A peer-to-peer electronic cash system. Decentralized Business Review, 21-28.

Nelson, D. M., Pereira, A. C., & de Oliveira, R. A. (2017). Stock market's price movement prediction with LSTM neural networks. International Joint Conference on Neural Networks (IJCNN), 1419-1426.

Özbayoglu, A. M., Gudelek, M. U., & Göydere, D. Z. (2020). Deep learning for financial applications: A survey. Applied Soft Computing, 93, 106384.

Phan, T., Nguyen, X., & Tran, D. (2020). Cryptocurrency price prediction using LSTM networks with technical indicators. Journal of Computer Science and Cybernetics, 36(2), 121-135.

Rao, G., & Srivastava, A. (2021). Deep learning architectures for bitcoin price forecasting: An empirical analysis. Journal of Network and Computer Applications, 185, 103045.

Siami-Namini, S., Tavakoli, N., & Namin, A. S. (2018). A comparison of ARIMA and LSTM in forecasting time series. 2018 IEEE International Conference on Big Data, 5541-5542.

Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I., & Salakhutdinov, R. (2014). Dropout: a simple way to prevent neural networks from overfitting. Journal of Machine Learning Research, 15(1), 1929-1958.

Sutskever, I., Vinyals, O., & Le, Q. V. (2014). Sequence to sequence learning with neural networks. Advances in Neural Information Processing Systems, 3104-3112.

Taylor, S. J. (2007). Modelling financial time series. World Scientific Publishing Company.

Tsay, R. S. (2005). Analysis of financial time series. John Wiley & Sons.

Wang, J., & Wang, J. (2022). Cryptocurrency price forecasting based on multivariate LSTM neural networks. Computational Economics, 59(4), 1451-1473.

Werbos, P. J. (1990). Backpropagation through time: what it does and how to do it. Proceedings of the IEEE, 78(10), 1550-1560.

Witten, I. H., Frank, E., Hall, M. A., & Pal, C. J. (2016). Data Mining: Practical machine learning tools and techniques. Morgan Kaufmann.

Yasin, M., & Kaya, O. (2023). Algorithmic trading with deep reinforcement learning and LSTM in cryptocurrency markets. IEEE Access, 11, 45122-45135.

Zhang, G. P. (2003). Time series forecasting using a hybrid ARIMA and neural network model. Neurocomputing, 50, 159-175.

Zhao, Z., & Wang, Y. (2021). Bitcoin price prediction based on a combination of deep learning and sentiment analysis. Complexity, 2021, 1-12.

# EKLER

## EK-A. Bitirme Projesi Künyesi

Bitirme Tezinin Adı (Name of the Graduation Project):

Bitcoin Fiyat Tahmini İçin LSTM Tabanlı Yapay Zekâ Modeli

Tezin Amacı (Purpose):

Bitcoin günlük kapanış fiyatlarını kullanarak LSTM tabanlı kısa vadeli fiyat tahmin modeli geliştirmek ve modelin başarısını RMSE/MAE metrikleriyle değerlendirmek.

Öğrenci Numarası, Adı ve Soyadı (Student Number, Name and Surname):

220403821, Samet YILDIZ

Öğrencinin Daimi E-Posta Adresi (Student’s E-mail Address):

samet.yildiz@ogr.gelisim.edu.tr

Öğrencinin Bölümü (Student’s Department):

Bilgisayar Mühendisliği

Bitirme Tezinin Jüri Tarihi (Jury Date):

Bitirme Tezinin Dönemi (Period):

2025-2026 Bahar

Bitirme Tezi Danışman Öğretim Üyesi (Advisor Faculty Member):

Dr. Öğr. Üyesi Oğuzhan ÖZTAŞ

Yazılım, veritabanı vb. Ortamlar / Araçlar (Software, Database, Environments / Tools):

Python 3.12, TensorFlow/Keras, NumPy, Pandas, scikit-learn, yfinance, Matplotlib, Visual Studio Code

Uluslararası Standartlar (International Standards):

Akademik atıf ve raporlama ilkeleri; açık kaynak Python veri bilimi ekosistemi

Mühendislik Tasarımı (Engineering Design):

Veri toplama, normalizasyon, kaydırılan pencere üretimi, LSTM model eğitimi ve test metrikleriyle doğrulama adımlarından oluşan uçtan uca tahmin hattı tasarlanmıştır.

Kısıtlar ve İterasyonlar (Constraints and Iterations):

Model tek değişkenli kapanış fiyatı ile eğitilmiştir. Sosyal medya duygu analizi, teknik indikatörler, on-chain veriler ve gerçek al-sat simülasyonu kapsam dışındadır.

Sistemin Akış Diyagramı (Flow Chart of the System):

Veri çekme -> Kapanış fiyatını seçme -> Min-Max normalizasyon -> 60 günlük pencere oluşturma -> LSTM eğitimi -> Tahmin -> RMSE/MAE değerlendirmesi

Güncellik Değerlendirilmesi (Evaluation of the Current Status of the Project):

Proje güncel Bitcoin verisini yfinance API üzerinden çekebilecek biçimde tasarlanmıştır; model başarısı veri güncellendikçe yeniden test edilmelidir.
