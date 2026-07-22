# Road Traffic Accident Analysis

Pipeline phân tích **tai nạn giao thông đường bộ tại Great Britain năm 2024** dựa trên dữ liệu STATS19 của UK Department for Transport. Project kết hợp thống kê mô tả, kiểm định Chi-square, Logistic Regression và Random Forest để phân tích và dự đoán mức độ nghiêm trọng của va chạm.

Project này được tổ chức theo phong cách của repository tham khảo `Face_recognition_PCA_and_SVM`, nhưng toàn bộ nội dung, notebook, module và bài toán đã được chuyển sang **Road Traffic Accident Analysis**.

## Mục tiêu

- Mô tả phân bố va chạm fatal, serious và slight.
- Xác định các yếu tố đường sá, ánh sáng, thời tiết, thời gian và khu vực liên quan đến va chạm nghiêm trọng.
- Kiểm định mối liên hệ giữa mức độ nghiêm trọng và các biến phân loại bằng Chi-square và Cramér's V.
- Huấn luyện và so sánh Logistic Regression với Random Forest.
- Cung cấp quy trình có thể chạy lại bằng notebook, module Python, unit tests và CLI dự đoán.

## Kết quả trong báo cáo MAI391

Khi chạy trên file collision STATS19 chính thức năm 2024, báo cáo đi kèm ghi nhận:

- 100,927 va chạm được cảnh sát ghi nhận.
- 25,069 va chạm fatal hoặc serious, tương đương 24.84%.
- Logistic Regression: ROC-AUC 0.638, recall severe 0.596.
- Random Forest: ROC-AUC 0.647, accuracy 0.659.
- Tỷ lệ severe cao hơn ở khu vực nông thôn, đường 60 mph và nơi tối không có chiếu sáng.

Các con số trên là kết quả từ báo cáo đầy đủ trong `docs/`. File mẫu trong `sample_data/` chỉ dùng để kiểm tra quy trình và không tái hiện các metric của dữ liệu thật.

## Quy trình notebook

1. `01_Data_viewing.ipynb`: tải dữ liệu, kiểm tra cấu trúc, tạo biến tháng/giờ, thống kê phân bố severity.
2. `02_Statistical_analysis.ipynb`: thống kê theo nhóm, trực quan hóa và kiểm định Chi-square/Cramér's V.
3. `03_Modeling.ipynb`: tiền xử lý, chia train/test, huấn luyện Logistic Regression và Random Forest, đánh giá ROC-AUC và feature importance.

## Chuẩn bị dữ liệu

Tải file chính thức:

- Collisions 2024: `https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-2024.csv`
- Data guide 2024: `https://assets.publishing.service.gov.uk/media/691c6440e39a085bda43eed6/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2024.xlsx`

Đặt CSV vào:

```text
data/dft-road-casualty-statistics-collision-2024.csv
```

Nếu không có file thật, notebook sẽ tự dùng `sample_data/collisions_sample.csv` và hiển thị cảnh báo dữ liệu demo.

## Chạy nhanh

Yêu cầu Python 3.10 trở lên.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Chạy unit tests:

```bash
python -m unittest discover -s tests -v
```

Chạy toàn bộ notebook:

```bash
python scripts/run_notebooks.py
```

Smoke test với dữ liệu mẫu:

```bash
python test.py
```

Huấn luyện model bằng CLI:

```bash
python -m road_accident_analysis.cli train \
  data/dft-road-casualty-statistics-collision-2024.csv \
  --model-output artifacts/road_severity_model.joblib \
  --metrics-output outputs/model_metrics.json
```

Dự đoán từ một CSV mới:

```bash
python predict.py input_collisions.csv --output outputs/predictions.csv
```

## Cấu trúc chính

```text
Road_Traffic_Accident_Analysis/
├── 01_Data_viewing.ipynb
├── 02_Statistical_analysis.ipynb
├── 03_Modeling.ipynb
├── DATASET.md
├── README.md
├── predict.py
├── test.py
├── run_all.ps1
├── requirements.txt
├── pyproject.toml
├── data/
├── sample_data/
├── docs/
├── Image/
├── scripts/
├── src/road_accident_analysis/
└── tests/
```

## Giới hạn

- STATS19 chỉ bao gồm va chạm gây thương tích được báo cáo cho cảnh sát trên đường công cộng.
- Project dự đoán severity khi va chạm đã xảy ra, không dự đoán xác suất xảy ra tai nạn.
- Dữ liệu collision-only không chứa đầy đủ thông tin tài xế, phương tiện, nạn nhân và lưu lượng giao thông.
- Feature importance là đóng góp dự đoán, không phải quan hệ nhân quả.

## Nguồn

- UK Department for Transport, Road safety open data.
- STATS19 collision data, 2024.
- Báo cáo MAI391 đi kèm trong thư mục `docs/`.

## License

Phần mã nguồn trong project dùng MIT License. Dữ liệu STATS19 tuân theo điều khoản của nguồn công bố chính thức; project không phân phối lại toàn bộ dữ liệu gốc.
