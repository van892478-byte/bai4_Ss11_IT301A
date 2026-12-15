"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-6): ").strip()

        if chon == "1":
            print(f"Đang đọc: {reader.current}")
        elif chon == "2":
            ma_nhap = input("Mã bài: ")
            try:
                ma_bai = visit(reader, ma_nhap)
                print(f"Đang đọc: {ma_bai}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "3":
            try:
                ma_bai = go_back(reader)
                print(f"Đang đọc: {ma_bai}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "4":
            try:
                ma_bai = go_forward(reader)
                print(f"Đang đọc: {ma_bai}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "5":
            print("1. Quay lại  2. Tiến tới")
            loai = input("Chọn loại lịch sử: ").strip()
            if loai == "1":
                ds = history(reader, "back")
                print(", ".join(ds) if ds else "(trống)")
            elif loai == "2":
                ds = history(reader, "forward")
                print(", ".join(ds) if ds else "(trống)")
            else:
                print("Lựa chọn không hợp lệ.")
        elif chon == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
