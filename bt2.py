play_list = ["Shape of You","Blinding Light","Perfect"]
while True:
    check_decision = input("========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========\n"
                           "1. Thêm bài hát vào danh sách phát \n"
                           "2. Xem danh sách phát\n"
                           "3. Xóa bài hát khỏi danh sách \n"
                           "4. Sắp xếp và trích xuất danh sách \n"
                           "5. Thoát chương trình \n"
                           "=================================================\n"
                           "Nhập lựa chọn của bạn: "
                           )
    if check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                while True:
                    check_choice = input("--- THÊM BÀI HÁT ---\n"
                                        "1. Thêm vào cuối danh sách\n"
                                        "2. Chèn vào vị trí cụ thể \n"
                                        "3. Trở về menu chính\n"
                                        "Nhập lựa chọn: "
                                        )
                    if check_choice.isalpha():
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    else:
                        choice = int(check_choice)
                        match choice:
                            case 1:
                                song_name = input("Nhập vào tên bài hát: ").strip().title()
                                if song_name=="":
                                    print("Tên bài hát không được rỗng")
                                else:
                                    play_list.append(song_name)
                                    print(f"Đã thêm thành công bài hát {song_name}\n")
                                    print(f"Số lượng bài hát hiện tại trong play list: {len(play_list)}")
                            case 2:
                                song_name = input("Nhập vào tên bài hát: ").strip().title()
                                if song_name=="":
                                    print("Tên bài hát không được rỗng")
                                else:
                                    index = int(input(f"Nhập vào vị trí bạn muốn thêm (index: 0 - {len(play_list)-1}): "))
                                    if index < 0 or index > len(play_list) -1:
                                        print(f"Chỉ nhập từ 0 đến {len(play_list) - 1}")
                                    else:
                                        play_list.insert(index,song_name)
                                        print(f"Đã thêm thành công bài hát {song_name}\n")
                                        print(f"Số lượng bài hát hiện tại trong play list: {len(play_list)}")
                            case 3:
                                print("Trở về menu chính")
                                break
                            case _:
                                print("Lựa chọn không hợp lệ, chỉ chọn từ 1 - 3")
            case 2:
                if len(play_list) >0:
                    print("--- DANH SÁCH PHÁT --- ")
                    for i in play_list:
                        print(f"{play_list.index(i)+1}.     {i}")
                    print("\n")
                    print(f"Tổng số bài hát hiện tại: {len(play_list)}")
                else:
                    print("Danh sách phát hiện đang trống!")
            case 3:
                if len(play_list)> 0:
                    while True:
                        check_choice = input("--- XÓA BÀI HÁT ---\n"
                                            "1. Xóa theo tên bài hát\n"
                                            "2. Xóa theo index \n"
                                            "3. Trở về menu chính\n"
                                            "Nhập lựa chọn: "
                                            )
                        if check_choice.isalpha():
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        else:
                            choice = int(check_choice)
                            match choice:
                                case 1:
                                    found = False
                                    del_name = input("Nhập vào tên bài hát: ").strip().title()
                                    for i in play_list:
                                        if del_name == i:
                                            found = True
                                            play_list.remove(del_name)
                                            print(f"Đã xóa thành công bài hát {del_name}")
                                            break
                                    if not found:
                                        print("Không tìm thấy bài hát trong danh sách phát.")
                                case 2:
                                    found = False
                                    del_index = int(input("Nhập vào chỉ số index bài hát muốn xóa: "))
                                    for i in play_list:
                                        if play_list.index(i)==del_index:
                                            found = True
                                            play_list.pop(del_index)
                                            print(f"Đã xóa thành công bài hát có index {del_index}")
                                            break
                                    if not found:
                                        print("Không tìm thấy bài hát trong danh sách phát.")
                                case 3:
                                    print("Trở về menu chính")
                                    break
                                case _:
                                    print("Lựa chọn không hợp lệ, chỉ chọn từ 1 - 3")
                else:
                    print("Danh sách phát hiện đang trống!")
            case 4:
                if len(play_list) > 0:
                    while True: 
                        check_choice = input("--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH  ---\n"
                                            "1. Sắp xếp sách phát theo bảng chữ cái từ A-Z\n"
                                            "2. Hiển thị 3 bài hát đầu tiên\n"
                                            "3. Trở về menu chính\n"
                                            "Nhập lựa chọn: "
                                            )
                        if check_choice.isalpha():
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        else:
                            choice = int(check_choice)
                            match choice:
                                case 1:
                                    sort_list = sorted(play_list)
                                    print("--- DANH SÁCH PHÁT --- ")
                                    for i in sort_list:
                                        print(f"{sort_list.index(i)+1}.     {i}")
                                    print("\n")
                                    print(f"Tổng số bài hát hiện tại: {len(sort_list)}")
                                case 2:
                                    print("--- 3 Bài hát đầu tiên trong playlist ---")
                                    for i in range(3):
                                        print(f"{i+1}. {play_list[i]}")
                                case 3:
                                    print("Trở về menu chính")
                                    break
                                case _:
                                    print("Lựa chọn không hợp lệ, chỉ chọn từ 1 - 3")
                else:
                    print("Danh sách phát hiện đang trống!")
            case 5:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, chỉ chọn từ 1 - 5")

'''
Cách giải quyết các bẫy dữ liệu đưa ra
Bẫy 1 — Thao tác với danh sách rỗng: Nếu người dùng chọn Chức năng 2 (Xem), Chức năng 3 (Xóa) hoặc Chức năng 4 (Sắp xếp/Trích xuất) khi danh sách phát chưa có bài hát nào, chương trình cần thông báo: "Danh sách phát hiện đang trống!" và quay lại menu chính.
    Sử dụng if-else kết hợp với len() để lấy độ dài list, nếu như độ dài <=0 thì thông báo đnag chưa có bài hát nào
    Ngược lại, cho tiếp tục các chức năng
Bẫy 2 — Xóa bài hát không tồn tại: Nếu người dùng chọn xóa theo tên, nhưng tên bài hát không có trong danh sách (lưu ý phân biệt hoa thường), hệ thống phải thông báo: "Không tìm thấy bài hát trong danh sách phát." và không được để chương trình bị crash (lỗi văng ứng dụng).
    Sử dụng vòng lặp for để duyệt qua list,if-else để so sánh và sử dụng một biến cờ. Trong trường hợp không tìm thấy, thông báo không tồn tianj
    ngươc lại, cho xóa bài hát với tên được đưa vào biến nhập
Bẫy 3 — Chỉ số (Index) vượt quá giới hạn: Khi người dùng chèn hoặc xóa theo số thứ tự, nếu người dùng nhập vị trí lớn hơn độ dài của danh sách hoặc là số âm không hợp lệ, hệ thống cần báo lỗi: "Vị trí không hợp lệ."
    sử dụng if-else để kiểm tra index người dùng nhập vào là số âm hoặc quá với độ dài của list-1 thì thông báo vị trí không hợp lệ
    ngược lại, tiếp tục cho chạy các chức năng sau  
Bẫy 4 — Nhập lựa chọn menu không hợp lệ: Nếu người dùng nhập các giá trị như abc, @, 2.5 ở các màn hình chọn chức năng (menu chính hoặc menu phụ), chương trình cần thông báo "Lựa chọn không hợp lệ, vui lòng nhập số nguyên" và yêu cầu nhập lại thay vì dừng chương trình.
    Sử dụng vòng lặp while kết hợp với if-else và isalpha để xác định liệu người dùng có nhập chữ cái không, nếu có thông báo không hợp lệ và yêu cầu nhập lại
    ngược lại, tiếp tục sử dụng match-case để kiểm tra, nếu các lựa chọn hợp lệ, cho phép người dùng truy cập vào các chức năng trong menu,
    ngược lại thông báo khôg hợp lệ và yêu cầu nhập lại
'''