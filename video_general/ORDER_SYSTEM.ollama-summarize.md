[ollama:qwen3.5:4b | 1 đoạn | 8s | dữ liệu ĐỎ]

- **Quy trình hoạt động**: Khách gửi yêu cầu trên web (không thu tiền) → Bạn duyệt đơn → Claude điều phối lập kế hoạch → Worker thực thi việc (host/laptop) → Claude soát lại → Bạn duyệt cuối cùng để giao khách; hệ thống sử dụng HTTPS, không mở port ra mạng.
- **Cấu trúc kỹ thuật**: Host chạy orchestrator chính và worker GPU/NHE/LLM trong khung giờ rảnh; Laptop là dự phòng với các mode NHE/LLM; mọi kết nối đều từ máy đi ra web, không chia sẻ ComfyUI ra Internet.
- **Chế độ AI linh hoạt**: Việc viết bài/script/prompts có thể giao cho Gemini (giảm tải hạn mức) hoặc Claude Pro; nếu Gemini lỗi/hết hạn mức thì tự động chuyển sang Claude; lập kế hoạch và soát việc luôn do Claude đảm nhiệm.
- **Bảo mật & Vận hành**: Web kiểm duyệt đơn là chốt chặn chống spam, không đưa thông tin liên hệ khách vào brief gửi AI; mỗi máy có token riêng, file qua link có hạn, giới hạn dung lượng tải lên và chỉ chạy loại việc trong `TASK_TYPES`.
- **API & Thử nghiệm**: Hệ thống sử dụng các endpoint để quản lý sự kiện đơn và nhiệm vụ (claim, heartbeat, upload, complete); có thể chạy thử ngay trên laptop bằng mock server và demo order mà không cần web thật.
