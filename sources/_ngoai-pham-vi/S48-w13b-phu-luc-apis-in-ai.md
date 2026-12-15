<!-- source: S48 | 01-BAI-GIANG/Slides/W13b_Phu-luc_APIs-in-AI.pptx -->
# [S48] W13b_Phu-luc_APIs-in-AI.pptx

<!-- Slide number: 1 -->
# Lập Trình API trong AI
Bài giảng 100 phút
Giảng viên: [Tên Thầy/Cô]

<!-- Slide number: 2 -->
# Mục tiêu học tập
- Hiểu khái niệm API & vai trò trong AI
- Phân biệt REST, gRPC, GraphQL
- Thực hành gọi API AI bằng Python
- Xây dựng ứng dụng nhỏ tích hợp API AI

<!-- Slide number: 3 -->
# API là gì?
• API = Application Programming Interface
• Vai trò: cầu nối giữa ứng dụng và dịch vụ AI
• Ví dụ: Chatbot dùng API NLP, Camera dùng API Vision

<!-- Slide number: 4 -->
# REST API & HTTP Methods
• Các phương thức: GET, POST, PUT, DELETE
• Đặc điểm: JSON, HTTP request/response
• Authentication: API key, OAuth2

<!-- Slide number: 5 -->
# Flow API cơ bản
Client → API Server → AI Model → Response (JSON)

<!-- Slide number: 6 -->
# Demo API đơn giản
Ví dụ: gọi API Cat Facts

import requests
url = 'https://catfact.ninja/fact'
response = requests.get(url)
print(response.json())

<!-- Slide number: 7 -->
# API trong AI
Các API phổ biến:
- Hugging Face Inference API (NLP, CV)
- Google Cloud Vision/Translate
- OpenAI API (Text, Image, Embedding)

<!-- Slide number: 8 -->
# Ví dụ: Sentiment Analysis
Input: 'I love learning AI with APIs!'
Output: Positive (0.97)

→ Client gửi text → API → Trả kết quả (Positive/Neutral/Negative)

<!-- Slide number: 9 -->
# Thực hành nhóm
• Nhiệm vụ:
- Nhập câu → gọi API → hiển thị cảm xúc
- (Mở rộng) Nhập URL ảnh → API phân loại ảnh
• Làm việc nhóm 2–3 sinh viên

<!-- Slide number: 10 -->
# Tổng kết
• API = cầu nối ứng dụng ↔ AI model
• Nắm vững REST API, authentication
• Thực hành gọi API bằng Python
• Ứng dụng: chatbot, dịch ngôn ngữ, phân tích ảnh

<!-- Slide number: 11 -->
# Hướng nghiên cứu & Bài tập về nhà
Nghiên cứu: REST vs gRPC trong AI thời gian thực

Bài tập:
1. Tích hợp thêm 1 API khác (dịch, sinh văn bản).
2. Viết báo cáo ngắn về ứng dụng thực tế.