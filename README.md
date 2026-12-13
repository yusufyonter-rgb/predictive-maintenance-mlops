# Kestirimci Bakım MLOps Projesi

## Proje Hakkında

Bu proje, AI4I 2020 Predictive Maintenance veri setini kullanarak makinelerde meydana gelebilecek arızaları önceden tahmin etmeyi amaçlayan uçtan uca bir MLOps çalışmasıdır.

Proje kapsamında veri analizi, veri ön işleme, makine öğrenmesi modellerinin eğitimi, model karşılaştırması, hiperparametre optimizasyonu, deney takibi, model kayıt işlemleri ve model servisleştirme gerçekleştirilmiştir.

## Kullanılan Teknolojiler

- Python
- Pandas ve NumPy
- Scikit-learn
- Matplotlib ve Seaborn
- Git ve DVC
- MLflow
- FastAPI
- Streamlit
- Uvicorn
- Jupyter Notebook

## Proje Yapısı

```text
predictive-maintenance-mlops/
├── api/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
├── frontend/
│   └── app.py
├── data/
│   └── raw/
├── notebooks/
│   └── 01_eda.ipynb
├── reports/
│   └── figures/
├── src/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .dvcignore
```

## Veri Seti

Projede AI4I 2020 Predictive Maintenance veri seti kullanılmıştır.

- Toplam kayıt: 10.000
- Özellik sayısı: 14
- Hedef değişken: Machine Failure

Veri seti DVC kullanılarak versiyonlanmıştır.

## Gerçekleştirilen Çalışmalar

1. Python sanal ortamının oluşturulması.
2. Git ile proje versiyon kontrolünün sağlanması.
3. DVC ile veri setinin versiyonlanması.
4. Keşifsel veri analizi (EDA) ve görselleştirme.
5. Veri temizleme ve özellik mühendisliği.
6. Eğitim ve test veri setlerinin ayrılması.
7. Verilerin StandardScaler ile ölçeklendirilmesi.
8. DummyClassifier, Logistic Regression ve Random Forest modellerinin karşılaştırılması.
9. Özellik önemlerinin incelenmesi.
10. MLflow ile deney takibi.
11. GridSearchCV ile hiperparametre optimizasyonu.
12. MLflow Model Registry ile model kaydı ve test edilmesi.
13. FastAPI ile tahmin servisinin oluşturulması.
14. Streamlit ile kullanıcı arayüzünün geliştirilmesi.
15. Git commit ve tag kullanılarak proje sürümlerinin yönetilmesi.

## Model Sonuçları

Model değerlendirmesinde doğruluk, kesinlik, duyarlılık ve F1 skoru kullanılmıştır.

Random Forest modelinin test sonuçları:

| Metrik | Sonuç |
|---|---:|
| Accuracy | 0.990 |
| Precision | 0.945 |
| Recall | 0.765 |
| F1 Score | 0.846 |

Model, MLflow Model Registry üzerinde `predictive-maintenance-rf` adıyla kaydedilmiştir.

## MLflow Model Registry

Model Registry üzerinden kayıtlı model yönetimi gerçekleştirilmiştir.

- Model adı: `predictive-maintenance-rf`
- Champion alias: `champion`
- Challenger alias: `challenger`

FastAPI uygulaması modeli MLflow Model Registry üzerinden yüklemektedir.

## Kurulum

Projeyi yerel bilgisayarda çalıştırmak için:

```bash
git clone https://github.com/yusufyonter-rgb/predictive-maintenance-mlops.git
cd predictive-maintenance-mlops
python -m venv .venv
```

Sanal ortamı etkinleştirin:

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Gerekli paketleri yükleyin:

```bash
pip install -r requirements.txt
```

DVC veri setini indirin:

```bash
dvc pull
```

## Uygulamayı Çalıştırma

Uygulama üç ayrı terminal üzerinden çalıştırılmaktadır.

### 1. MLflow Sunucusu

```bash
mlflow server --backend-store-uri sqlite:///mlflow.db --port 5000
```

MLflow arayüzü:

`http://127.0.0.1:5000`

### 2. FastAPI Sunucusu

```bash
uvicorn api.main:app --reload --reload-dir api --port 8000
```

Swagger API dokümantasyonu:

`http://127.0.0.1:8000/docs`

Sağlık kontrolü:

`http://127.0.0.1:8000/health`

### 3. Streamlit Arayüzü

```bash
streamlit run frontend/app.py
```

Streamlit arayüzü:

`http://localhost:8501`

## API Endpointleri

| Endpoint | Metot | Açıklama |
|---|---|---|
| `/` | GET | API ana sayfası |
| `/health` | GET | API ve model durumunu kontrol eder |
| `/predict` | POST | Makine verilerinden arıza tahmini yapar |

## Test Sonuçları

FastAPI ve Streamlit üzerinden iki farklı senaryo test edilmiştir.

| Test | Arıza Tahmini | Arıza Olasılığı |
|---|---:|---:|
| Normal çalışma senaryosu | 0 | %0 |
| Arıza senaryosu | 1 | %99 |

API testlerinde HTTP 200 yanıtı alınmıştır.

## Git Versiyonlama

Proje geliştirme aşamaları Git commit sistemiyle takip edilmektedir.

Önemli commitler:

- FastAPI ile MLflow Model Registry entegrasyonu.
- Streamlit ile makine arıza tahmin arayüzü.

İlk tamamlanmış API ve arayüz sürümü:

`v1.0.0`

## Sonuç

Bu proje kapsamında veri versiyonlamadan model eğitimine, deney takibinden model kayıt ve servis işlemlerine kadar temel MLOps süreçleri uygulanmıştır.

FastAPI ve Streamlit entegrasyonu sayesinde eğitilmiş model, kullanıcı girdileri üzerinden makine arızası tahmini yapabilecek şekilde servisleştirilmiştir.