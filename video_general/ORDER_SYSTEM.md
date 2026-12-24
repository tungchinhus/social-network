# Hệ thống đơn hàng: web ⇄ Claude điều phối ⇄ worker host/laptop

Khách gửi yêu cầu (viết bài / dựng video) trên web — **web chỉ nhận thông tin, không thu tiền** → **bạn duyệt đơn** → **Claude điều phối** (gói Pro, qua Claude Code, không có công cụ) lập kế hoạch
→ web giữ hàng đợi việc → **worker** trên host/laptop nhận việc, làm, tải kết quả lên → Claude soát → **bạn duyệt** → giao khách.
Hai máy ở hai mạng khác nhau vẫn chạy: mọi kết nối đều từ máy **đi ra** web (HTTPS), không mở port, không đưa ComfyUI ra Internet.

| Thành phần | File | Chạy ở |
|---|---|---|
| Điều phối (Claude) | `tools/orders/orchestrator.py` | host = chính; laptop = dự phòng (`--machine laptop`, chỉ nhận sự kiện chờ quá `backup_delay_minutes`) |
| Worker | `tools/orders/worker.py --mode gpu nhe llm` | host: `gpu` (chỉ trong khung giờ rảnh) + `nhe` + `llm`; laptop: `nhe llm` |
| Loại việc + kiểm tra | `tools/orders/common.py` (`TASK_TYPES`) | — |
| Thực thi việc | `tools/orders/handlers.py` | — |
| API giả lập để thử / bản tham chiếu cho web | `tools/orders/mock_server.py` | máy bạn |

## Vai của Claude
- **Điều phối** (orchestrator): đọc đơn + trạng thái, trả JSON hành động: `plan`, `retry`, `cancel_task`, `ready_for_review`, `ask_owner`, `reject_order`.
- **Viết** (việc `llm`): `write_article`, `write_script`, `write_prompts` — mặc định do **Claude** viết (chỉ giao Gemini khi bật `gemini_tasks`, xem mục Gemini bên dưới); Claude soát lại ở bước `ready_for_review`.
- Cả **host và laptop đều có Claude Pro**: host điều phối chính, laptop dự phòng; cả hai chạy worker `llm`.
- Mọi lần gọi: `claude -p --tools "" --strict-mcp-config --safe-mode --no-session-persistence --system-prompt-file <file tạm>` trong thư mục tạm → không shell, không đọc file, không mạng, không nạp CLAUDE.md/plugin/hook của máy (cần Claude Code có `--safe-mode`; đã thử với 2.1.300).
  Nội dung khách được bọc trong `<khach_hang>` và coi là dữ liệu. Kế hoạch bị script kiểm tra (loại việc, giới hạn tham số, phụ thuộc)
  trước khi gửi; máy chạy (`gpu/nhe/llm`) do bảng `TASK_TYPES` quyết định, không do Claude.

## Cài đặt
1. Mỗi máy: Python 3.10+, đăng nhập Claude Code (`claude` chạy được trong terminal) trên máy chạy orchestrator/`llm`.
2. Chép `tools/orders/config.example.json` → `config.json`, điền `web_url`, `token` (mỗi máy một token), `machine`, `gpu_window` (vd. `23:00-03:00`), `work_dir`.
   Không đưa `config.json` lên git/chia sẻ (chứa token).
3. Host: ComfyUI theo `HOST_24GB_SETUP.md`; xuất workflow API cho `wan_i2v/ltx2/upscale` vào `tools/orders/workflows/` (xem README ở đó).
4. Máy chạy `transcribe`: `pip install faster-whisper`; máy chạy `finish/assemble`: ffmpeg trong PATH.

## Chạy (bạn tự bật)
```
# Host
python tools/orders/orchestrator.py
python tools/orders/worker.py --mode gpu nhe llm      # gpu tự chỉ nhận việc trong gpu_window, dừng trước 15 phút
# Laptop
python tools/orders/orchestrator.py --machine laptop
python tools/orders/worker.py --mode nhe llm --machine laptop
```

## Thử ngay không cần web thật (bước 1, trên laptop Windows, dùng Claude Pro thật)
Mở 3 cửa sổ PowerShell tại thư mục dự án:
```
# Cửa sổ 1 — máy chủ giả lập
python tools/orders/mock_server.py --port 8787 --token test
# Cửa sổ 2 — Claude điều phối (cấu hình thử: tools/orders/config.mock.json)
$env:ORDERS_CONFIG = "tools\orders\config.mock.json"; python tools/orders/orchestrator.py
# Cửa sổ 3 — worker viết bài + việc nhẹ
$env:ORDERS_CONFIG = "tools\orders\config.mock.json"; python tools/orders/worker.py --mode nhe llm
```
Rồi ở cửa sổ thứ 4 (hoặc cửa sổ 1 mới):
```
python tools/orders/demo_order.py article "Viết bài 600 chữ giới thiệu cà phê muối Huế cho fanpage quán"
python tools/orders/demo_order.py --state      # xem tiến độ; bài viết nằm ở projects/_orders_test/<đơn>/<việc>/out/
```
`ORDERS_CONFIG` chọn file cấu hình khác `config.json` (để thử mà không đụng cấu hình thật).

## Test
```
python -m unittest discover -s tools/orders/tests -v
```
Không gọi Claude/Gemini/ComfyUI thật.

## API web cần làm (mọi request có `Authorization: Bearer <token máy>`, header `X-Machine`)
| Endpoint | Gửi | Nhận |
|---|---|---|
| `POST /api/orchestrator/claim` | `{machine, min_age_minutes}` | 204 nếu không có; hoặc `{event:{id,type,order_id,task_id?,error?}, lease_seconds, order:{id,kind,brief,deadline?,attachments:[{name,size}]}, tasks:[{id,type,status,params,depends_on,error}], workers:{...}}` |
| `POST /api/orchestrator/{event_id}/result` | `{actions:[...], note}` | 200 — web **kiểm tra lại** loại việc/tham số rồi áp dụng, đánh dấu sự kiện xong |
| `POST /api/orchestrator/{event_id}/release` | `{error}` | trả sự kiện về hàng đợi |
| `POST /api/tasks/claim` | `{machine, modes:[gpu,nhe,llm], max_minutes, types:[...]}` | 204; hoặc `{task:{id,order_id,type,params,inputs:[{name,url,source:"task"|"attachment"}]}, lease_seconds}` |
| `POST /api/tasks/{id}/heartbeat` | `{}` | gia hạn lease; hết lease → việc về `ready` |
| `POST /api/tasks/{id}/upload-url` | `{filename,size}` | `{put_url}` (link S3/R2 có hạn, worker PUT thẳng file) |
| `POST /api/tasks/{id}/complete` | `{outputs:[tên file], seconds, machine}` | 200 |
| `POST /api/tasks/{id}/fail` | `{error, retryable}` | retryable & <3 lần → `ready`; ngược lại `failed` + sự kiện `task_failed` |
| `POST /api/tasks/{id}/release` | `{reason}` | trả về `ready`, không tính lần thử |

Đơn mới vào trạng thái `pending_approval`; chỉ khi bạn bấm duyệt (`POST /api/orders/{id}/approve`, hoặc `/decline` kèm `reason`) web mới tạo sự kiện `new_order`.
Thông tin liên hệ của khách (tên, SĐT, email) lưu riêng trên web, **không** đưa vào `brief` gửi cho Claude/worker.
Sự kiện web tạo ra: `new_order` (sau khi duyệt), `task_failed`, `all_tasks_done` (tuỳ chọn thêm `gpu_window_open`). Một đơn chỉ có một sự kiện được khoá tại một thời điểm.
Link `put_url`/`url` phải là `http(s)`, có chữ ký và hạn dùng; `complete` chỉ được nhận khi việc đang `running` và mọi file trong `outputs` đã tải lên.
Việc được giao khi mọi `depends_on` đã `done`; `inputs` = file kết quả của các việc phụ thuộc + file khách gửi.
Trạng thái đơn: `pending_approval → new → in_progress → review` (bạn duyệt → giao) / `need_owner` / `reject_pending_owner`.

## Gemini viết thay Claude (tuỳ chọn, giảm tải hạn mức Claude)
- Client: `tools/gemini_client.py` (chỉ thư viện chuẩn). Khoá: biến môi trường `GEMINI_API_KEY` (tạo ở aistudio.google.com).
  Chép `tools/gemini_config.example.json` → `gemini_config.json`, điền `models` theo `python tools/gemini_client.py --list-models`
  (model chính trước, dự phòng sau), đặt `rpm` thấp hơn hạn mức trong aistudio.google.com/rate-limit.
- **Mặc định tắt** (`"gemini_tasks": []`): nội dung đơn không được gửi sang Gemini. Muốn bật, sửa trong `tools/orders/config.json`: `"gemini_tasks": ["write_article", "write_script", "write_prompts"]` (chọn việc nào giao Gemini),
  `"gemini_fallback_claude": true` (Gemini lỗi/hết hạn mức → Claude viết). Điều phối/lập kế hoạch đơn **luôn là Claude**.
- Client tự giãn nhịp theo `rpm`, thử lại khi 429/503, hết hạn mức ngày của một model → chuyển model kế tiếp; đếm số lần gọi ở
  `tools/.gemini_state.json`.
- **Dữ liệu:** dự án cá nhân, dùng gói Gemini miễn phí. Không đưa dữ liệu công ty vào. Gói miễn phí có thể được Google dùng để cải thiện sản phẩm;
  nếu sau này nhận đơn có thông tin cá nhân của khách thật → bỏ loại việc đó khỏi `gemini_tasks` hoặc dùng khoá trả phí.

## Bảo mật & vận hành
- Web không thu tiền nên ai cũng gửi đơn được: **bước duyệt đơn là chốt chặn chính** (chống spam, tránh đốt khung giờ GPU và hạn mức Claude).
  Thêm captcha/giới hạn số đơn theo SĐT/email/IP, giới hạn dung lượng file tải lên.
- Dữ liệu cá nhân khách (theo Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân): ghi rõ mục đích thu thập và xin đồng ý trên form,
  chỉ lưu thông tin cần thiết, có cách xoá khi khách yêu cầu.
- Token riêng từng máy, thu hồi được; file qua link có hạn; giới hạn kích thước/loại file khách tải lên.
- Worker chỉ chạy loại việc trong `TASK_TYPES`; không bao giờ chạy lệnh lấy từ nội dung đơn.
- Luôn có bước bạn duyệt trước khi giao; đơn dùng mặt/giọng người thật không có đồng ý → Claude đề xuất từ chối, bạn quyết định.
- Gói Pro có hạn mức theo chu kỳ vài giờ và theo tuần; lỗi/hết hạn mức → sự kiện/việc tự quay lại hàng đợi.
  Trước khi nhận đơn trả tiền của khách, kiểm tra điều khoản Anthropic về dùng gói Pro cho dịch vụ tự động; khi cần, chỉ việc thay
  `run_claude()` trong `common.py` bằng lời gọi Claude API — phần còn lại giữ nguyên.
