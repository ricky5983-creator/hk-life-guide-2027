import io
import os
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

ordered_files = [
    "香港高性價比人生指南（2027 實證版）.pdf",
    "香港高性價比人生指南（2027 實證版）· 第二章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第三章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第四章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第五章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第六章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第七章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第八章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第九章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第十章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第十一章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第十二章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第十三章.pdf",
    "香港高性價比人生指南（2027 實證版）· 第十四章.pdf",
    "香港高性價比人生指南（2027 實證版）· 附錄與文獻.pdf",
]

output_file = "香港高性價比人生指南（2027 實證版）_完整合併版.pdf"

missing = [f for f in ordered_files if not os.path.exists(f)]
if missing:
    print("找不到以下檔案：")
    for m in missing:
        print(" -", m)
    raise SystemExit(1)

temp_writer = PdfWriter()
chapter_ranges = []
current_page = 1

for f in ordered_files:
    reader = PdfReader(f)
    n = len(reader.pages)
    chapter_ranges.append((f, current_page, current_page + n - 1))
    for page in reader.pages:
        temp_writer.add_page(page)
    current_page += n

total_pages = len(temp_writer.pages)
final_writer = PdfWriter()

for idx, page in enumerate(temp_writer.pages):
    page_num = idx + 1
    if page_num > 1:
        w = float(page.mediabox.width)
        h = float(page.mediabox.height)
        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=(w, h))
        c.setFont("Helvetica", 9)
        c.setFillColorRGB(0.35, 0.35, 0.35)
        c.drawRightString(w - 40, 24, f"{page_num} / {total_pages}")
        c.save()
        packet.seek(0)
        overlay = PdfReader(packet)
        page.merge_page(overlay.pages[0])
    final_writer.add_page(page)

with open(output_file, "wb") as out:
    final_writer.write(out)

print(f"完成：{output_file}（共 {total_pages} 頁）")
for name, start, end in chapter_ranges:
    print(f" - {name}: 第 {start}–{end} 頁")
