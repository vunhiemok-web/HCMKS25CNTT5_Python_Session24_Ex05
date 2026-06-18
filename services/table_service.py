from data.database import table_records

from models.bistro_table import BistroTable

from utils.validator import *

from constants.messages import *


def display_tables():

    print()

    print(

        "--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---"

    )

    for index, table in enumerate(

            table_records,

            start=1

    ):

        print(

            f"{index}. "

            f"Mã bàn: {table.table_id} | "

            f"Sức chứa: {table.capacity} người | "

            f"Tạm tính: "

            f"{table.current_bill:,}đ | "

            f"Trạng thái: "

            f"{table.status}"

        )

    print("-" * 40)


def order_dish():

    table_id = input(

        "Nhập mã bàn: "

    ).strip().upper()

    if not BistroTable.is_valid_table_id(

            table_id

    ):

        print(INVALID_TABLE_ID)

        return

    table = find_table(

        table_id,

        table_records

    )

    if table is None:

        print("Không tìm thấy bàn!")

        return

    try:

        amount = int(

            input(

                "Nhập giá món: "

            )

        )

        if not is_positive_number(

                amount

        ):

            print(INVALID_AMOUNT)

            return

        table.order_dish(amount)

        print(

            f"Đã thêm "

            f"{amount:,}đ"

        )

    except:

        print(INVALID_AMOUNT)


def cancel_dish():

    table_id = input(

        "Nhập mã bàn: "

    ).strip().upper()

    table = find_table(

        table_id,

        table_records

    )

    if table is None:

        print("Không tìm thấy!")

        return

    try:

        amount = int(

            input(

                "Nhập số tiền hủy: "

            )

        )

        if amount <= 0:

            print(INVALID_AMOUNT)

            return

        if not table.cancel_dish(

                amount

        ):

            print(OVER_CANCEL)

            return

        print("Hủy món thành công!")

    except:

        print(INVALID_AMOUNT)


def update_vat():

    print(

        f"VAT hiện tại: "

        f"{BistroTable._vat_rate *100:.0f}%"

    )

    try:

        vat = float(

            input(

                "Nhập VAT mới: "

            )

        )

        if not is_valid_vat(vat):

            print(INVALID_VAT)

            return

        BistroTable.update_vat_rate(vat)

        print(

            "Cập nhật VAT "

            "thành công!"

        )

    except:

        print(INVALID_VAT)


def checkout():

    table_id = input(

        "Nhập mã bàn: "

    ).strip().upper()

    table = find_table(

        table_id,

        table_records

    )

    if table is None:

        print("Không tìm thấy!")

        return

    if table.current_bill == 0:

        print(EMPTY_BILL)

        return

    bill, total = table.checkout()

    print()

    print(

        f"HÓA ĐƠN "

        f"{table_id}"

    )

    print(

        f"Món ăn: "

        f"{bill:,}đ"

    )

    print(

        f"VAT: "

        f"{BistroTable._vat_rate*100:.0f}%"

    )

    print(

        f"Tổng tiền: "

        f"{total:,}đ"

    )


def show_menu():

    print()

    print(

        "===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN ====="

    )

    print(

        "1. Hiển thị bàn"

    )

    print(

        "2. Gọi món"

    )

    print(

        "3. Hủy món"

    )

    print(

        "4. Cập nhật VAT"

    )

    print(

        "5. Thanh toán"

    )

    print(

        "6. Thoát"

    )


def main():

    while True:

        show_menu()

        choice = input(

            "Chọn: "

        )

        if choice == "1":

            display_tables()

        elif choice == "2":

            order_dish()

        elif choice == "3":

            cancel_dish()

        elif choice == "4":

            update_vat()

        elif choice == "5":

            checkout()

        elif choice == "6":

            print(

                "Cảm ơn bạn "

                "đã sử dụng!"

            )

            break

        else:

            print(

                "Lựa chọn "

                "không hợp lệ!"

            )