number_of_bills = int(input("Nhập số lượng hóa đơn: "))

first_bill = float(input("Nhập giá trị hóa đơn thứ 1: "))

max_bill = first_bill
min_bill = first_bill

for i in range(2, number_of_bills + 1):
    bill = float(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if bill > max_bill:
        max_bill = bill

    if bill < min_bill:
        min_bill = bill

print("Hóa đơn lớn nhất:", max_bill)
print("Hóa đơn nhỏ nhất:", min_bill)