# Dataset

## Nguồn dữ liệu chính

Project sử dụng **STATS19 Road Safety Open Data** do UK Department for Transport công bố.

- Trang dữ liệu: `https://www.gov.uk/government/statistical-data-sets/road-safety-open-data`
- Collisions 2024 CSV: `https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-2024.csv`
- Data guide 2024: `https://assets.publishing.service.gov.uk/media/691c6440e39a085bda43eed6/dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2024.xlsx`

## File cần đặt trong project

```text
data/dft-road-casualty-statistics-collision-2024.csv
```

## Target

`collision_severity` được chuyển thành biến nhị phân:

- Fatal (1) hoặc Serious (2) → `severe = 1`
- Slight (3) → `severe = 0`

## Các nhóm biến chính

- Thời gian: `date`, `day_of_week`, `time`, `month`, `hour`
- Vị trí: `latitude`, `longitude`, `police_force`, `urban_or_rural_area`
- Đường: `first_road_class`, `road_type`, `speed_limit`, `trunk_road_flag`
- Nút giao: `junction_detail`, `junction_control`, `second_road_class`
- Môi trường: `light_conditions`, `weather_conditions`, `road_surface_conditions`
- Điều kiện đặc biệt: `special_conditions_at_site`, `carriageway_hazards`
- Cấu trúc va chạm: `number_of_vehicles`

## Dữ liệu mẫu

`sample_data/collisions_sample.csv` là dữ liệu tổng hợp được tạo để kiểm tra code và notebook. Không dùng dữ liệu mẫu để kết luận chính sách hoặc so sánh với kết quả trong báo cáo.
