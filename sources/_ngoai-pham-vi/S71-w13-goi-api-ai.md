<!-- source: S71 | 02-THUC-HANH-LAB/Code-mau/W13_Goi-API-AI.py -->
# [S71] W13_Goi-API-AI.py

from pptx import Presentation
from pptx.util import Inches, Pt

# Khởi tạo Presentation
prs = Presentation()

# --- Slide 1: Title ---
slide = prs.slides.add_slide(prs.slide_layouts[0])
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Lập Trình API trong AI"
subtitle.text = "Bài giảng 100 phút\nGiảng viên: [Tên Thầy/Cô]"

# --- Slide 2: Mục tiêu học tập ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Mục tiêu học tập"
content = slide.placeholders[1]
content.text = (
    "- Hiểu khái niệm API & vai trò trong AI\n"
    "- Phân biệt REST, gRPC, GraphQL\n"
    "- Thực hành gọi API AI bằng Python\n"
    "- Xây dựng ứng dụng nhỏ tích hợp API AI"
)

# --- Slide 3: API là gì? ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "API là gì?"
content = slide.placeholders[1]
content.text = (
    "• API = Application Programming Interface\n"
    "• Vai trò: cầu nối giữa ứng dụng và dịch vụ AI\n"
    "• Ví dụ: Chatbot dùng API NLP, Camera dùng API Vision"
)

# --- Slide 4: REST API & HTTP Methods ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "REST API & HTTP Methods"
content = slide.placeholders[1]
content.text = (
    "• Các phương thức: GET, POST, PUT, DELETE\n"
    "• Đặc điểm: JSON, HTTP request/response\n"
    "• Authentication: API key, OAuth2"
)

# --- Slide 5: Flow API cơ bản ---
slide = prs.slides.add_slide(prs.slide_layouts[5])
slide.shapes.title.text = "Flow API cơ bản"
txBox = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(2))
tf = txBox.text_frame
tf.text = "Client → API Server → AI Model → Response (JSON)"

# --- Slide 6: Demo API đơn giản ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Demo API đơn giản"
content = slide.placeholders[1]
content.text = (
    "Ví dụ: gọi API Cat Facts\n\n"
    "import requests\n"
    "url = 'https://catfact.ninja/fact'\n"
    "response = requests.get(url)\n"
    "print(response.json())"
)

# --- Slide 7: API trong AI ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "API trong AI"
content = slide.placeholders[1]
content.text = (
    "Các API phổ biến:\n"
    "- Hugging Face Inference API (NLP, CV)\n"
    "- Google Cloud Vision/Translate\n"
    "- OpenAI API (Text, Image, Embedding)"
)

# --- Slide 8: Ví dụ Sentiment Analysis ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Ví dụ: Sentiment Analysis"
content = slide.placeholders[1]
content.text = (
    "Input: 'I love learning AI with APIs!'\n"
    "Output: Positive (0.97)\n\n"
    "→ Client gửi text → API → Trả kết quả (Positive/Neutral/Negative)"
)

# --- Slide 9: Thực hành nhóm ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Thực hành nhóm"
content = slide.placeholders[1]
content.text = (
    "• Nhiệm vụ:\n"
    "- Nhập câu → gọi API → hiển thị cảm xúc\n"
    "- (Mở rộng) Nhập URL ảnh → API phân loại ảnh\n"
    "• Làm việc nhóm 2–3 sinh viên"
)

# --- Slide 10: Tổng kết ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Tổng kết"
content = slide.placeholders[1]
content.text = (
    "• API = cầu nối ứng dụng ↔ AI model\n"
    "• Nắm vững REST API, authentication\n"
    "• Thực hành gọi API bằng Python\n"
    "• Ứng dụng: chatbot, dịch ngôn ngữ, phân tích ảnh"
)

# --- Slide 11: Hướng nghiên cứu & Bài tập về nhà ---
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Hướng nghiên cứu & Bài tập về nhà"
content = slide.placeholders[1]
content.text = (
    "Nghiên cứu: REST vs gRPC trong AI thời gian thực\n\n"
    "Bài tập:\n"
    "1. Tích hợp thêm 1 API khác (dịch, sinh văn bản).\n"
    "2. Viết báo cáo ngắn về ứng dụng thực tế."
)

# --- Lưu file ---
prs.save("APIs_in_AI.pptx")
print("Đã tạo file APIs_in_AI.pptx thành công!")