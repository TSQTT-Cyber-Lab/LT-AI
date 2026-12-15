# Cần chạy thủ công trên NotebookLM

Lý do: MCP `notebooklm` chưa xác thực (`get_health` → `authenticated=false`, thư viện notebook trống) và phiên chạy không tương tác nên không đăng nhập trình duyệt được. Giảng viên chạy `setup_auth` + `add_notebook` (URL ở `course.json → notebooklm.notebook_url`), hoặc dán prompt vào notebooklm.google.com rồi lưu kết quả.

Thay `{COURSE}` = "Lập trình AI", `{N}` = 15. Prompt gốc nằm trong `prompts/notebooklm-manual.md`.

| Việc | Prompt | File đích | Lệnh đăng ký |
|---|---|---|---|
| 1 | Giai đoạn 1 (khung đề cương 15 tuần) | `sources/notebooklm/khung-de-cuong.md` | `python scripts/sources.py add --type notebooklm --title "Khung đề cương 15 tuần" --file sources/notebooklm/khung-de-cuong.md` |
| 2 | Giai đoạn 4 (rà soát logic) — chạy SAU việc 1 | `sources/notebooklm/ra-soat-logic.md` | tương tự |
| 3 | Giai đoạn 2 cho từng chủ đề dưới đây | `sources/notebooklm/chu-de-<slug>.md` | tương tự |

Chủ đề cho Giai đoạn 2 (theo 4 chương của S01):
1. `nen-tang-ml` — Nền tảng KHDL và ML (Chương 1)
2. `deep-learning-transformer` — Deep Learning, Transformer, tokenization, embedding (Chương 2, Module 2.1–2.2)
3. `prompt-engineering` — Prompt Engineering và NotebookLM (Module 2.3)
4. `lap-trinh-llm-fine-tuning` — generate(), decoding, LoRA/QLoRA, LLM cục bộ (Chương 3)
5. `rag-agent` — RAG, Gemini, AI Agent, Function Calling, Guardrails (Module 4.1–4.2)
6. `llmops-dao-duc` — FastAPI, Docker, Evals, đạo đức và quản trị AI (Module 4.3–4.4)
