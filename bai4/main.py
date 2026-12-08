
from lo_trinh import (
    make_route,
    check_name,
    insert_stop,
    remove_stop,
    reverse_route,
    rotate_route
)


def show_route(route):
    if len(route) == 0:
        print("Lộ trình đang trống.")
        return

    result = []

    for i in range(len(route)):
        result.append(f"{i + 1}. {route[i]}")

    print(" -> ".join(result))


def read_position(message):
    value = input(message).strip()

    try:
        return int(value)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def add_stop(route):
    try:
        pos = read_position("Vị trí chèn: ")
        name = input("Tên điểm dừng: ")

        moves = insert_stop(route, pos, name)

        print(f"Đã chèn vào vị trí {pos} (dịch {moves} điểm).")

    except ValueError as error:
        print(f"Lỗi: {error}")


def delete_stop(route):
    try:
        pos = read_position("Vị trí xóa: ")

        name, moves = remove_stop(route, pos)

        print(f"Đã xóa {name} (dịch {moves} điểm).")

    except ValueError as error:
        print(f"Lỗi: {error}")


def rearrange_route(route):
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")

    choice = input("Chọn cách sắp lại: ").strip()

    if choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")

    elif choice == "2":
        try:
            k = read_position("Bắt đầu từ điểm thứ: ")

            swaps = rotate_route(route, k)

            print(f"Đã xoay ({swaps} lần đổi chỗ).")

        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    route = make_route()

    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")

    while True:
        print("1. Xem lộ trình")
        print("2. Chèn điểm dừng")
        print("3. Xóa điểm dừng")
        print("4. Sắp lại lộ trình")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_route(route)

        elif choice == "2":
            add_stop(route)

        elif choice == "3":
            delete_stop(route)

        elif choice == "4":
            rearrange_route(route)

        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
