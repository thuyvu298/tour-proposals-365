# Tour proposals – 365 Travel (bản trình bày tour gửi đối tác)

Mỗi tour là một file PDF A4, dùng để pitch cho đối tác. File được dựng từ nội dung trong `tours/<key>/data.py`, theo một mẫu thiết kế dùng chung trong `kit/`.

## Nơi lưu
- **Bản chính: kho GitHub `thuyvu298/tour-proposals-365`** (nhánh `main`). Mọi chỉnh sửa commit và push vào đây.
- Trang claude.ai "365 Travel Tour Proposals" (https://claude.ai/artifact/N1zYE1QCH5228ogt5jSRag) là nơi team xem và tải PDF. Sau khi sửa PDF, đăng lại các file đã đổi lên trang này (`library.html` là trang chính, giữ nguyên đường dẫn `output/...`, cập nhật `manifest.json`).

## Cấu trúc
```
kit/            mẫu dùng chung: build.py (dựng PDF), style.css, render.js, fonts/, assets/logo.png, prep.py
maptool/        fixmap.py + cc.py: xoá / vẽ lại nét đứt trên bản đồ tuyến (PNG nền teal)
tours/<key>/    data.py (toàn bộ nội dung tour), img/ (ảnh), src/orig.md (nội dung file .docx gốc), REPORT.md (nếu có)
output/         PDF hoàn chỉnh – đây là file gửi đối tác
```
Các tour hiện có (key → file): taste, classic, heritage, beach, family, active, ichl (Indochina Highlights), discovery (Indochina Discovery), deep (Deep in Indochina), vncam (Vietnam & Cambodia).

Tiền tệ: mặc định GBP. Tour nào báo giá bằng tiền khác thì đặt `CURRENCY_SYMBOL`, `CURRENCY_CODE` và `PRICE_NOTE` trong `data.py` (ví dụ vncam dùng USD). Không tự quy đổi.

## Dựng lại một tour
```bash
python3 kit/build.py tours/<key>        # -> output/<TOUR["file"]>.pdf
```
- Cần Python 3 (Pillow, pypdf), Node và Playwright (Chromium). Trên Claude Code cloud đã cài sẵn.
- Ảnh được tự nén theo kích thước in (thư mục `_opt/`, không commit), nên mỗi PDF chỉ khoảng 2–3,5 MB, gửi email được.
- Sửa nội dung thì sửa `data.py`. Sửa thiết kế thì sửa `kit/`, sau đó **dựng lại tất cả tour** và so chữ trước/sau (`pdftotext` + `diff`) để chắc không tour nào bị ảnh hưởng ngoài ý muốn.
- Tour mới từ file .docx: `pandoc orig.docx -t markdown --wrap=none --extract-media=. -o orig.md` trong `tours/<key>/src/`, rồi `python3 -I kit/prep.py tours/<key>` (chuyển ảnh, dò ảnh trùng), rồi viết `data.py` theo đúng cấu trúc của `tours/taste/data.py`.

## Bản Word (.docx)
```bash
python3 kit/build_docx.py tours/<key>   # -> output/word/<TOUR["file"]>.docx
```
- Cùng nội dung với PDF: cả `build.py` và `build_docx.py` đọc `data.py` qua `kit/common.py`. Sửa nội dung một lần rồi dựng lại cả PDF lẫn Word.
- Font được **nhúng vào file** (Montserrat, Montserrat ExtraBold, Roboto, cùng font ký hiệu `TourSymbols.ttf` chứa ★ → ⇄ ✓ ✕ mà font thương hiệu không có), nên mở trên máy không cài font vẫn đúng format. Không đổi font trong Word sang font chưa nhúng.
- Dải điểm đến làm bằng đoạn văn tô nền (không dùng bảng), để Word, LibreOffice và Google Docs đều giữ nó đi liền với nội dung ngày.
- Kiểm tra sau khi dựng: `soffice --headless --convert-to pdf <file>.docx` rồi `pdffonts`. Chỉ được thấy Montserrat, Roboto, TourSymbols.
- Trang lưu trữ không phục vụ file .docx, nên bản Word được đăng dưới dạng base64: `base64 -w 0 output/word/X.docx > output/word-web/X.docx.b64.txt`. Nút "Tải Word" trên trang tự giải mã lại thành .docx. Thư mục `output/word-web/` không commit vào Git.

## Quy tắc đã chốt với người dùng (bắt buộc)
1. **Không chắc thì không sửa.** Giữ nguyên chữ gốc và đưa vào báo cáo. Chỉ sửa khi kiểm chứng được bằng 2 nguồn độc lập, hoặc khi chính tài liệu tự mâu thuẫn. Mỗi chỗ sửa về số liệu/thông tin phải ghi kèm căn cứ.
2. **Báo cáo sau mỗi tour** (tiếng Việt): (a) chính tả/ngữ pháp, (b) số liệu/thông tin + căn cứ, (c) ảnh đã thay (ngày, cũ → mới, lý do), (d) nội dung thêm mới cần kiểm tra, (e) điểm nghi ngờ chưa sửa.
3. **Hạ Long / Lan Hạ:** ngày rời du thuyền, khách **về lại Hà Nội (~2 h 30)** rồi mới bay từ Nội Bài. Không bao giờ bay thẳng từ Hạ Long/Lan Hạ. Tiêu đề, lời văn, bảng Route và **bản đồ** đều phải theo đúng quy tắc này.
4. **Nhà thờ Đức Bà Sài Gòn:** luôn ghi "(exterior visit, subject to restoration progress)".
5. **Ảnh:** trong cùng một ngày không được có ảnh trùng hoặc gần trùng. Ảnh phải khớp nội dung ngày. Ảnh thay lấy từ Wikimedia Commons, chỉ dùng giấy phép CC0/PD/CC BY/CC BY-SA, và ghi tác giả vào `PHOTO_CREDITS`.
6. **Branding** theo file báo giá mẫu của 365 Travel: tiêu đề Montserrat, chữ thân Roboto, cam đất #BF673A, điểm nhấn vàng #F7A600, logo 365travel.
7. **Giá:** net/người, **giữ đúng tiền tệ của file gốc**. Mặc định GBP; tour nào báo giá tiền khác (ví dụ vncam: USD) thì đặt `CURRENCY_SYMBOL`/`CURRENCY_CODE`/`PRICE_NOTE` trong `data.py` của tour đó. Tiền tệ mới chỉ được **thêm** theo từng tour: không xoá, không đổi mặc định GBP, không quy đổi giá của các tour khác. Tour Family và các tour Indochina bắt đầu từ nhóm 3–4 khách (đúng như vậy). Chênh lệch phụ thu phòng đơn giữa 2 mùa là bình thường, vì mùa cao/thấp điểm mỗi nước khác nhau.
8. Bảng **Route & transfers** là số ước lượng (trừ chỗ lấy từ file gốc). Luôn ghi rõ là "indicative".

## Câu hỏi còn mở (chờ người dùng trả lời – cập nhật khi đã chốt)
- **classic:** Ngày 10 có bữa trưa trên đường nhưng mã bữa chỉ (B). Hạng phòng tàu đêm / Topas Ecolodge. Hội An 3★ "Palace Suite".
- **heritage:** Ngày 13: hoạt động tùy chọn nào nằm trong giá. HCMC → Vĩnh Long 3–3,5 h. Tên "Whale Temple (Bon Van Duy Vinh)". Quyền dùng ảnh img25 (có chữ ký tác giả).
- **beach:** phụ thu phòng đơn luôn bằng giá nhóm 13–15 trừ £13 (nghi lỗi công thức).
- **family:** Ngày 7: vườn rau thơm ở đâu.
- **active:** 3★ mùa 2 cao hơn mùa 1 (£1,687 so với £1,682). Ảnh Ngày 8 có phải Hang Tiên không. Ngày 13 có 2 ảnh kayak giống nhau.
- **ichl:** Ngày 3 làng nổi Chong Khneas hay Kampong Phluk.
- **discovery:** "Victory → Independence Monument" (Ngày 2), nhờ kiểm tra lại. Có khôi phục chữ "open-air" (Russian Market) không. Cách viết "Psah Tuol Thom Pong". Hội An 3★ "Palace Suite".
- **vncam:** Ngày 2 cần chốt lịch tối với bên motorbike (ghi chú nội bộ đã gỡ). Ngày 6 (Đà Nẵng) và 7 (Bà Nà) chưa có ảnh. "Da Nang Han River Hotel" nhưng web songhanhotel.com.vn. Hilton Da Nang chưa có link. Hội An 3★ "Palace Suite". Ngày 15 làng nổi nào. Bản đồ dựng bằng `maptool/vncam_map.py` từ nền bản đồ discovery. Ảnh lấy lại từ thư viện các tour khác (t*/f*/d* = taste/family/discovery).
- **discovery (ảnh):** img16 (Angkor Wat, Ngày 4) có watermark "Unsplash+", nên thay.
- **deep:**
  - Hạng giá (4★/5★/5★ luxury) so với hạng khách sạn (3★/4★/5★).
  - Giá nhóm 7–9 cao hơn nhóm 5–6.
  - Khách sạn Lampang; Phitsanulok không có lựa chọn 5★.
  - "Victory Monument" Phnom Penh (cần thống nhất với discovery).
  - Chùa Ngọc Hoàng "trong Chợ Lớn".
  - Câu "designed and built by Gustave Eiffel".
  - "Michelin street food tour".
  - Ghi Hạ Long hay Lan Hạ.
  - Dinh Độc Lập được thăm 2 lần.
  - Chữ "PHITSANULOKE" in sẵn trong ảnh bản đồ.
- Đã chốt, không hỏi lại: visa Campuchia/Lào/Thái đã thêm vào Excluded. Link Sokha = sokhahotels.com.kh/angkor. "Garnier Room" (Le Bel Air) là tên thật, giữ nguyên. Koulen Central Hotel đúng. Vé tàu đêm Active nằm trong Excluded. Pu Luong Valley Home do Puluong Retreat quản lý. Hang Tiên thuộc huyện Tuyên Hóa (giữ chữ gốc).
