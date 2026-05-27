
total_price = 0

for i in range(1, 8):

    salary = int(input(f'Nhập vào doanh thu của ngày thứ {i}: '))

    total_price = total_price + salary
    print(f'Doanh thu ngày thứ {i}')

total_price = total_price / 7
print(f'Doanh thu trung bình của ngày trong mỗi tuần:{total_price} ')

print(f'Tổng doanh thu của 7 ngày: {total_price}')

if total_price >= 5:
    print(f'Tổng số ngày có doanh thu lớn hơn 5000000: {total_price}')
else:
    print('Không có ngày nào trong tuần có doanh thu hơn 5')