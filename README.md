# Kestirimci Bakım MLOps Projesi

## Proje Hakkında

Bu proje, AI4I 2020 Predictive Maintenance veri setini kullanarak makinelerde meydana gelebilecek arızaları önceden tahmin etmeyi amaçlayan uçtan uca bir MLOps çalışmasıdır.

Proje kapsamında veri analizi, veri ön işleme, makine öğrenmesi modellerinin eğitimi, model karşılaştırması, hiperparametre optimizasyonu, deney takibi ve model kayıt işlemleri gerçekleştirilmiştir.

## Kullanılan Teknolojiler

- Python
- Pandas ve NumPy
- Scikit-learn
- Matplotlib ve Seaborn
- Git ve DVC
- MLflow
- FastAPI
- Jupyter Notebook

## Proje Yapısı

```text
predictive-maintenance-mlops/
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

## Kurulum

Projeyi yerel bilgisayarda çalıştırmak için:

```bash
git clone <repository-url>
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

## MLflow'u Başlatma

```bash
mlflow server --backend-store-uri sqlite:///mlflow.db --port 5000
```

MLflow arayüzü:

`http://127.0.0.1:5000`

## FastAPI'yi Başlatma

```bash
uvicorn main:app --reload
```

API dokümantasyonu:

`http://127.0.0.1:8000/docs`

## Sonuç

Bu proje kapsamında veri versiyonlamadan model eğitimine, deney takibinden model kayıt ve servis işlemlerine kadar temel MLOps süreçleri uygulanmıştır.