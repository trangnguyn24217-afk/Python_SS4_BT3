invoice_count = int(input("Nhập tổng số lượng hóa đơn trong ca: "))

max_invoice = 0
min_invoice = 0

for i in range(1, invoice_count + 1):
    money = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if i == 1:
        max_invoice = money
        min_invoice = money

    if money > max_invoice:
        max_invoice = money

    if money < min_invoice:
        min_invoice = money

print("----- KẾT QUẢ -----")
print("Hóa đơn lớn nhất:", max_invoice, "VNĐ")
print("Hóa đơn nhỏ nhất:", min_invoice, "VNĐ")