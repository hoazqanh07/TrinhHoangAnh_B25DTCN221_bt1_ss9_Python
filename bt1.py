delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders[2] = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

"""
Sau khi chạy dòng lệnh delivery_orders.insert(0, "GE000") thì ngay lập tức đơn hàng GE00 sẽ chuyển lên trên đầu
delivery_orders[1] = "GE002-UPDATED" dòng này sai vì khi thêm đơn hàng GE00 vào thì vị trí index của toàn bộ danh sách bị thay đổi, lúc này vị trí đơn hàng GE002-UPDATED nằm ở vị trí thứ 2
delivery_orders.remove(3) sai vì trong remove lấy value chứ kh lấy index
transferred_order lỗi khi chưa khai báo biến, pop() trả xóa trả về 1 giá trị
"""