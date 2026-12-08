QUANTUM SURVEY — BẢN TOÀN CẢNH ĐÃ ĐỐI SOÁT THÊM — 20/10/2026

Trạng thái: bản thảo đang hoàn thiện, CHƯA được xác nhận submission-ready.
Tạp chí chưa chốt theo quyết định của tác giả; không tự rút ngắn bản toàn cảnh.
README này thay thế các README cũ trong thư mục làm việc đối với lần đóng gói này.

MỞ BẢN THẢO
Upload ZIP lên Overleaf, chọn main.tex; class và hình nằm cùng cấp.
Toàn bộ nội dung nằm trong một main.tex. PDF kèm theo được biên dịch cục bộ
bằng Tectonic 0.17.0; chưa kiểm tra phiên biên dịch trực tiếp trên Overleaf.
Kết quả hiện tại: 120 trang, 138 tài liệu đều được trích dẫn, 26 công thức
được gắn nhãn và tham chiếu. Không có tham chiếu chéo bị thiếu.
138 = 132 nguồn trong tập tổng hợp + 2 nguồn nền tảng + 3 hướng dẫn báo cáo
+ 1 công trình đối chiếu phương pháp được thêm ngày 20/10/2026.
Nguồn bổ sung không được cộng ngược vào lưu đồ tuyển chọn ban đầu.

SỬA ĐỔI THỰC CHẤT CỦA ĐỢT NÀY
1. Khôi phục ghi nhận truy xuất: 300 nguồn ưu tiên = 133 đã đánh giá toàn văn,
   160 lần truy xuất thất bại/không phải PDF, 7 nguồn không có vị trí truy cập
   trong bản ghi cũ. Không diễn giải thất bại tải là loại trừ khoa học.
2. Sửa định lý tổng quát hóa QML: giữ hệ số logarithm, giả thiết loss/locality,
   dữ liệu iid và phần sai lệch còn lại khi các cổng thay đổi ít.
3. Tách kết quả surface-SC và repetition-SC, thay tên ghép mã sai.
4. Sửa mô tả kiến trúc photonic GKP/squeezed-vacuum; không gán cơ chế fusion
   của công trình liên quan thành cơ chế của blueprint đang được dẫn.
5. Ghi rõ tomography dùng dữ liệu tổng hợp, không phải thực nghiệm phần cứng.
6. Phân biệt threshold ước lượng số với kết quả chứng minh; sửa lệch cột QSVT
   và dòng đầu bảng khoảng trống nghiên cứu.
7. Thêm đối chiếu Metric–Noise–Resource; không nhận là mới những nguyên tắc
   full-stack resource accounting đã được công bố.

TÁI LẬP VÍ DỤ
Trong môi trường Python có NumPy và Matplotlib:
  python verify_state_channel.py
  python verify_added_examples.py
  python render_added_examples.py
Các lệnh ghi đè đầu ra cùng tên; nên chạy trong bản sao giải nén.
Hai mã MATLAB check_added_examples.m và state_channel_matlab.m được cung cấp
nhưng CHƯA chạy trong môi trường này. Hình hiện tại là hình dựng bằng Python
từ mô hình toán, không phải số đo thực nghiệm hoặc kết quả chạy MATLAB.

PHẠM VI KIỂM TRA
Đã kiểm tra cấu trúc 82 dòng kết quả: mỗi dòng có 4 cột và có trích dẫn.
Đã kiểm tra số cột của toàn bộ 16 bảng dài; không còn lỗi lệch cột được phát hiện.
17 dòng được đối chiếu có mục tiêu ở mức kết quả chính/loại bằng chứng trong
đợt này. Đây không phải xác minh toàn bộ khẳng định trong cả 82 dòng.
Đã kiểm tra số học và khóa nguồn của PRISMA, không xác nhận có hai người
phản biện độc lập; hồ sơ trả về được ghi nhận đúng là AI-assisted.
Kiểm tra hình và bố cục có phạm vi cụ thể trong visual_QA_reconciled_20261020.txt.
Hai bộ kiểm tra số đã chạy lại: 165.344 và 28.384 phép so sánh đều đạt ngưỡng
tương ứng. Những con số này không phải số thực nghiệm phần cứng hay kiểm chứng
toàn bộ kiến thức trong survey.

CÒN CẦN HOÀN TẤT
- Đối chiếu đầy đủ kết quả–giả thiết–nguồn và phiên bản đã đọc/đã xuất bản.
- So sánh phương pháp với các survey gần nhất và cập nhật đủ các miền nghiên cứu;
  tìm bổ sung ngày 20/10 chỉ là tìm có mục tiêu, không đổi cutoff toàn corpus.
- Hoàn thiện hồ sơ báo cáo/replay PRISMA, xác nhận của tác giả và duyệt khoa học.
- Thực thi/đối chiếu MATLAB, rà toàn bộ trang và văn phong.
- Khi chọn tạp chí: đối chiếu quy định riêng, declarations, quyền hình và AI use.

PHÂN PHỐI
Gói Master_Overleaf_Reconciled không chứa thư viện nội bộ, toàn văn sách/bài báo,
hoặc hồ sơ lộ trình tiến sĩ. Gói tái lập được các ví dụ đi kèm, KHÔNG thay thế
một archive tìm kiếm và sàng lọc PRISMA đầy đủ.
Gói Author_Reconciled là HỒ SƠ RIÊNG vì chứa snapshot thư viện. Không gửi nguyên
gói này cho tạp chí hoặc reviewer.

KIỂM TRA HỒ SƠ RIÊNG
  python reconcile_retrieval.py
  python audit_evidence_tables.py
  python audit_revision.py
  python audit_release.py
record_semantic_review.py ghi/băm nhận xét đã được thực hiện sau khi đọc nguồn,
KHÔNG tự quyết định đúng/sai khoa học; cần text nguồn ở thư viện cục bộ.
semantic_review_20261020.json ghi phạm vi, vị trí nguồn và hạn chế từng mục.
revision_status_20261020.json ghi trạng thái khoa học và bước kế tiếp.

MNR có DOI 10.1103/PRXQuantum.4.040319; metadata được đối chiếu Crossref và arXiv.
Nội dung được đọc ở bản arXiv v3; chưa so sánh từng dòng với PDF nhà xuất bản.
Các preprint về benchmark phát hiện thêm chưa được dùng để tăng corpus tạp chí.

Q1 Research OS và Scientific Writing hỗ trợ kỷ luật bằng chứng; các công cụ
không phải cơ quan chứng nhận khoa học. Ghi nhận phần mềm hỗ trợ trình bày
(ngoài 138 tài liệu khoa học trong bản thảo):
Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026).
Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents.
https://doi.org/10.48550/arXiv.2609.00065
Metadata đã được đối chiếu arXiv ở đợt 19/10/2026, bản khi đó là v2.
