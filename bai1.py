tong_tien_hoa_don = int(input("Nhập tổng tiền hóa đơn: "))

if tong_tien_hoa_don >= 500000:
    tien_giam_gia = tong_tien_hoa_don * 10 / 100
else:
    tien_giam_gia = 0

so_tien_can_thanh_toan = tong_tien_hoa_don - tien_giam_gia

print("Số tiền được giảm:", tien_giam_gia, "VND")
print("Số tiền khách cần thanh toán:", so_tien_can_thanh_toan, "VND")