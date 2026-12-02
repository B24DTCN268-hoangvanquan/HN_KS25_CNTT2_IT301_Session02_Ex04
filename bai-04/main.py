"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for i, nv in enumerate(rows, start=1):
        print(f"{i}. {format_staff(nv)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    cach = input("Chọn cách xem: ").strip()

    if cach not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    if not staff:
        print(EMPTY)
        return

    if cach == "1":
        print_rows(staff)
    else:
        print_rows(ranking(staff))


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    cach = input("Chọn thao tác: ").strip()

    if cach not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    ma = input("Mã nhân viên: ")
    try:
        if cach == "1":
            doanh_so_txt = input("Doanh số cộng thêm (triệu): ")
            nv = add_sales(staff, ma, doanh_so_txt)
            print(f"Đã cập nhật: {format_staff(nv)}")
        else:
            nv_xoa = remove_staff(staff, ma)
            print(f"Đã xóa {nv_xoa[0]} - {nv_xoa[1]}. Còn {len(staff)} nhân viên.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    cach = input("Chọn thống kê: ").strip()

    if cach not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    if cach == "1":
        nguong_txt = input("Ngưỡng KPI (triệu): ")
        try:
            so_dat = count_kpi(staff, nguong_txt)
            print(f"Đạt KPI {nguong_txt.strip()} triệu: {so_dat}/{len(staff)} nhân viên.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    else:
        tb = average_sales(staff)
        if tb is None:
            print(EMPTY)
            return
        tb_str = f"{tb:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {tb_str} triệu.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            view_menu(staff)
        elif chon == "2":
            update_menu(staff)
        elif chon == "3":
            if not staff:
                print(EMPTY)
                continue
            cao, thap = best_and_worst(staff)
            print(f"Cao nhất: {format_staff(cao)}")
            print(f"Thấp nhất: {format_staff(thap)}")
        elif chon == "4":
            stats_menu(staff)
        elif chon == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()