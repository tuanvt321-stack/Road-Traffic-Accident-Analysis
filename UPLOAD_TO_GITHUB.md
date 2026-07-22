# Upload project to GitHub

## Cách 1: GitHub Desktop

1. Giải nén thư mục project.
2. Mở GitHub Desktop và chọn **File → Add local repository**.
3. Chọn thư mục `Road_Traffic_Accident_Analysis`.
4. Chọn **Create a repository** nếu được hỏi.
5. Commit toàn bộ file, sau đó chọn **Publish repository**.
6. Sao chép URL repository và dán vào cột `Links (data, codes, ...)`.

## Cách 2: Git command line

```bash
git init
git add .
git commit -m "Initial road traffic accident analysis project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Road_Traffic_Accident_Analysis.git
git push -u origin main
```

Không commit file dữ liệu CSV đầy đủ vì file lớn. README đã cung cấp đường dẫn tải dữ liệu chính thức.
