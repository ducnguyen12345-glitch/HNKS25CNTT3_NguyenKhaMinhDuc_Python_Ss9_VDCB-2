# Phân tích lỗi ngắn gọn
# Sau insert(0, "GE100-FAST"):
# ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']

# Các phần tử cũ bị đẩy sang phải.

# express_orders[1] = "GE102-UPDATED" sửa nhầm "GE101" vì "GE102-WRONG" đã chuyển sang index 2.
# "GE102-WRONG" nằm ở index 2.
# pop(3) dễ xóa sai theo vị trí, nên dùng:
# express_orders.remove("GE103-CANCEL")
# pop() không có index sẽ lấy phần tử cuối danh sách.
# current_order = express_orders.pop() lấy "GE104" thay vì đơn đầu tiên.
# Muốn lấy đơn đầu tiên:
# current_order = express_orders.pop(0)

# Cần sửa:
# express_orders[2] = "GE102-UPDATED"
# express_orders.remove("GE103-CANCEL")
# current_order = express_orders.pop(0)

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)