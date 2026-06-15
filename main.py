import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


class ItemNotFoundError(Exception):
    """Lỗi khi mã đồ uống không tồn tại."""
    pass


class InvalidQuantityError(Exception):
    """Lỗi khi số lượng <= 0."""
    pass


def menu():
    """Hiển thị menu chính."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def view_menu():
    """Hiển thị danh sách đồ uống."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, info in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{info['name']} - "
            f"{info['price']:,} VNĐ"
        )


def add_to_order(current_order):
    """Thêm món vào giỏ hàng."""

    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input(
            "Nhập mã đồ uống: "
        ).strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError

        quantity = int(
            input("Nhập số lượng: ")
        )

        if quantity <= 0:
            raise InvalidQuantityError

        current_order.append({
            "code": drink_code,
            "quantity": quantity
        })

        logging.info(
            f"Added {quantity} of "
            f"{drink_code} to order"
        )

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[drink_code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        logging.error(
            "ValueError - Invalid quantity input"
        )
        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

    except ItemNotFoundError:
        logging.warning(
            f"ItemNotFoundError - Code: "
            f"{drink_code}"
        )
        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

    except InvalidQuantityError:
        logging.warning(
            f"InvalidQuantityError - "
            f"Quantity: {quantity}"
        )
        print(
            "Số lượng phải lớn hơn 0!"
        )


def calculate_total(order):
    """Tính tổng tiền."""

    total = 0

    for item in order:
        code = item["code"]
        quantity = item["quantity"]

        total += (
            DRINK_MENU[code]["price"]
            * quantity
        )

    return total


def view_order(order):
    """Hiển thị giỏ hàng."""

    if not order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        "Mã SP | Tên đồ uống"
        "          | Đơn giá"
        "  | Số lượng | Thành tiền"
    )

    print("-" * 64)

    total = 0

    for item in order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        item_total = price * quantity

        total += item_total

        print(
            f"{code:<5} | "
            f"{name:<20} | "
            f"{price:>7,} | "
            f"{quantity:^8} | "
            f"{item_total:>10,} VNĐ"
        )

    print("-" * 64)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )


def checkout(order):
    """Thanh toán và xóa giỏ hàng."""

    if not order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return order

    total = calculate_total(order)

    print("\n--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")

        logging.info(
            "Checkout successful"
        )

        order.clear()

        print(
            "Giỏ hàng đã được làm trống."
        )

    elif confirm == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )

    return order


def main():
    """Hàm điều khiển chương trình."""

    current_order = []

    while True:
        menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:
            case "1":
                view_menu()

            case "2":
                add_to_order(current_order)

            case "3":
                view_order(current_order)

            case "4":
                current_order = checkout(
                    current_order
                )

            case "5":
                logging.info(
                    "Cashier logged out. "
                    "System shutdown."
                )

                print(
                    "\nĐã thoát ca làm việc. "
                    "Hẹn gặp lại!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ!"
                )


if __name__ == "__main__":
    main()