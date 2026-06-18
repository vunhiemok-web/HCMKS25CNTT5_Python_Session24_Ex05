"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================

1. Class Attributes
    - _vat_rate : Thuế VAT toàn nhà hàng

2. Instance Attributes

    Public
    - capacity : sức chứa bàn

    Private
    - __table_id
    - __current_bill

3. Methods

    Property
    - table_id
    - current_bill
    - status
    - total_payment

    Instance Method
    - order_dish()
    - cancel_dish()
    - checkout()

    Class Method
    - update_vat_rate()

    Static Method
    - is_valid_table_id()

===================================================================
"""


class BistroTable:

    _vat_rate = 0.08

    def __init__(self, table_id, capacity):

        self.__table_id = table_id.upper()

        self.capacity = capacity

        self.__current_bill = 0

    @property
    def table_id(self):

        return self.__table_id

    @property
    def current_bill(self):

        return self.__current_bill

    @property
    def status(self):

        if self.__current_bill == 0:

            return "Đang trống"

        return "Có khách"

    @property
    def total_payment(self):

        return int(

            self.__current_bill

            * (1 + BistroTable._vat_rate)

        )

    def order_dish(self, amount):

        self.__current_bill += amount

    def cancel_dish(self, amount):

        if amount > self.__current_bill:

            return False

        self.__current_bill -= amount

        return True

    def checkout(self):

        total = self.total_payment

        bill = self.__current_bill

        self.__current_bill = 0

        return bill, total

    @classmethod
    def update_vat_rate(cls, new_vat):

        cls._vat_rate = new_vat

    @staticmethod
    def is_valid_table_id(table_id):

        table_id = table_id.upper()

        return (

            table_id.startswith("TB")

            and

            len(table_id) >= 3

        )