num_invoices = int(input("Nhập số lượng hóa đơn trong ca: "))
max_invoice = None
min_invoice = None
for i in range(1, num_invoices + 1):
    invoice_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if max_invoice is None or invoice_value > max_invoice:
        max_invoice = invoice_value
    if min_invoice is None or invoice_value < min_invoice:
        min_invoice = invoice_value
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_invoice} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_invoice} VND")