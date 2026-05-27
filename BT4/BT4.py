lucky = 88

max_tunrs = 5
turns = 1

while turns <= max_tunrs:
    print('Bạn có tối đa 5 lượt chơi!')
    enter_game_number = int(input('nhập lượt chơi:'))

    if enter_game_number == lucky:
        print('chúc mừng bạn đã đoán đúng')
    elif enter_game_number > lucky:
        print('Bạn đoán số lớn hơn số may mắn, vui lòng nhập lại')
    elif enter_game_number < lucky:
        print('Bạn đoán số nhỏ hơn số may mắn, vui lòng nhập lại')
        turns += 1
        break

    if turns > enter_game_number:
        print('Bạn đã đoán hết lượt rồi!')
        print('chúc bạn may mắn lần sau')
        break




