
enter_the_amount = int(input('Nhập số tiền ban đầu của hóa đơn: '))

if enter_the_amount >= 500000:
    sum_amount = enter_the_amount * 0.9
    print('Hóa đơn của bạn lớn hơn 500000, được giảm 10%')
    print('Số tiền được giảm giá khi lớn hơn 500000', sum_amount)
else:
    print('Hóa đơn của bạn nhỏ hơn 500000, không được giảm giá')

print('Tổng số tiền ban đầu của hóa đơn: ', enter_the_amount)






