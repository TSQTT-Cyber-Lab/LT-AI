# LAB-14 — Dockerfile tham khảo (chưa build trên máy biên soạn/máy chấm: không có Docker daemon).
# Kết hợp mẫu FastAPI [W136] và phần người dùng không đặc quyền của mẫu `docker init` [W140] (bài giảng Ví dụ 6).
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

# 1) Chỉ chép requirements trước để tận dụng cache của lớp pip install
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 2) Tạo người dùng không đặc quyền
ARG UID=10001
RUN adduser --disabled-password --gecos "" --home "/nonexistent" \
    --shell "/sbin/nologin" --no-create-home --uid "${UID}" appuser

# 3) Chép mã nguồn sau cùng; tests/, du_lieu/, .env không vào image
COPY ./app /code/app

USER appuser
EXPOSE 8000
CMD ["fastapi", "run", "app/main.py", "--port", "8000"]
