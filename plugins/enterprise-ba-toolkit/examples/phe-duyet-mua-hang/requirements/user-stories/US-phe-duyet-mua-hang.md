# User Stories: Phê duyệt mua hàng

Tất cả story theo chuẩn INVEST, acceptance criteria dạng Gherkin. Truy vết về FR trong [BRD](../BRD-phe-duyet-mua-hang.md).

---

### US-001: Tạo đề nghị mua hàng
**Là** nhân viên mua hàng
**tôi muốn** tạo đề nghị mua hàng (PR) với đầy đủ thông tin
**để** khởi động quy trình phê duyệt nhanh và không sai sót.

- Truy vết: FR-001 | Ưu tiên: Must | Ước lượng: 5

```gherkin
Scenario: Tạo PR hợp lệ
  Given tôi đã đăng nhập với vai trò "Nhân viên mua hàng"
  When tôi tạo PR với hạng mục, số tiền, phòng ban và lý do
  Then PR được lưu ở trạng thái "Chờ duyệt"
    And một mã PR duy nhất được sinh ra

Scenario: Thiếu trường bắt buộc
  Given tôi đang tạo PR
  When tôi bỏ trống trường "số tiền"
  Then hệ thống chặn lưu và hiển thị lỗi rõ ràng
```

---

### US-002: Phê duyệt theo hạn mức
**Là** người duyệt
**tôi muốn** chỉ nhận các PR thuộc hạn mức của mình
**để** duyệt đúng thẩm quyền và không bị quá tải.

- Truy vết: FR-002, NFR-002 | Ưu tiên: Must | Ước lượng: 8

```gherkin
Scenario: Định tuyến lên cấp cao hơn khi vượt hạn mức
  Given tôi là "Quản lý" với hạn mức 50.000.000đ
    And có PR giá trị 80.000.000đ
  When PR được định tuyến phê duyệt
  Then PR xuất hiện ở hàng chờ của cấp cao hơn, không phải của tôi

Scenario: Phân tách nhiệm vụ (SoD)
  Given tôi là người tạo PR
  When PR được định tuyến phê duyệt
  Then tôi không thể tự phê duyệt PR đó
```

---

### US-003: Tự động phê duyệt dưới ngưỡng
**Là** tổ chức
**tôi muốn** PR giá trị nhỏ được auto-approve
**để** giảm tải phê duyệt thủ công và rút ngắn chu trình.

- Truy vết: FR-003 | Ưu tiên: Should | Ước lượng: 5

```gherkin
Scenario: Auto-approve dưới ngưỡng
  Given ngưỡng auto-approve là 5.000.000đ
    And có PR hợp lệ giá trị 3.000.000đ
  When PR được gửi
  Then PR chuyển ngay sang "Đã duyệt"
    And một bản ghi audit ghi rõ "tự động phê duyệt theo quy tắc"
```

---

### US-004: Từ chối kèm lý do
**Là** người duyệt
**tôi muốn** từ chối PR kèm lý do bắt buộc
**để** người đề nghị hiểu và chỉnh sửa.

- Truy vết: FR-004, FR-006 | Ưu tiên: Must | Ước lượng: 3

```gherkin
Scenario: Từ chối có lý do
  Given tôi đang xem một PR "Chờ duyệt"
  When tôi từ chối và nhập lý do
  Then PR chuyển sang "Bị từ chối"
    And người đề nghị nhận thông báo kèm lý do
    And audit trail ghi nhận hành động

Scenario: Từ chối thiếu lý do
  When tôi từ chối mà không nhập lý do
  Then hệ thống chặn và yêu cầu nhập lý do
```

---

### US-005: Sinh PO và đẩy ERP
**Là** kế toán
**tôi muốn** PO được sinh tự động và đẩy sang ERP sau khi duyệt
**để** loại bỏ nhập liệu tay và sai sót.

- Truy vết: FR-005, NFR-004 | Ưu tiên: Must | Ước lượng: 8

```gherkin
Scenario: Sinh PO sau khi duyệt
  Given một PR vừa được duyệt
  When hệ thống xử lý hậu phê duyệt
  Then một PO được sinh và đẩy sang ERP qua API
    And PO liên kết ngược tới PR gốc

Scenario: ERP không phản hồi
  Given ERP tạm thời không phản hồi
  When hệ thống cố đẩy PO
  Then PO được đưa vào hàng đợi và thử lại
    And không tạo PO trùng khi thử lại
```
