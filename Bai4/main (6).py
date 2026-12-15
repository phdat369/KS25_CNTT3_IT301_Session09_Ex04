"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = make_history()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                print("1. Mới nhất trước  2. Cũ nhất trước")
                order = input("Chọn thứ tự: ").strip()
                if order == "1":
                    print(history.to_text_backward())
                    print(history.size, "mục")
                elif order == "2":
                    print(history.to_text())
                    print(history.size, "mục")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "2":
                text = input("Tên phim: ")
                title, removed_title = watch(history, text)
                print("Đã ghi", title, "vào lịch sử.")
                if removed_title is not None:
                    print("Đã bỏ mục cũ nhất:", removed_title)
            elif choice == "3":
                title = undo_last(history)
                print("Đã xóa mục vừa xem:", title)
            elif choice == "4":
                text = input("Tên phim: ")
                title = import_old(history, text)
                print("Đã nhập mục cũ:", title)
            elif choice == "5":
                print("Đã thoát chương trình.")
                break
            else:
                print("Lựa chọn không hợp lệ.")
        except (ValueError, IndexError) as error:
            print("Lỗi:", error)



if __name__ == "__main__":
    main()
