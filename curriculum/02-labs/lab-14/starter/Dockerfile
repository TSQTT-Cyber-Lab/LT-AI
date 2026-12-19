# TODO (nhiệm vụ 4b): viết lại Dockerfile này cho đạt mọi quy tắc ở README (bản nháp ban đầu CÓ LỖI).
# Bố cục dự án: app/__init__.py, app/main.py, app/guard.py, requirements.txt; .env KHÔNG được vào image.
FROM python
COPY . .
RUN pip install -r requirements.txt
ENV GEMINI_API_KEY=thay-bang-khoa-that
EXPOSE 8000
CMD uvicorn main:app --host 0.0.0.0
