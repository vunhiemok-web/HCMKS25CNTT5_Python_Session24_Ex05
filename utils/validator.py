def find_table(table_id, table_records):

    table_id = table_id.upper()

    for table in table_records:

        if table.table_id == table_id:

            return table

    return None


def is_positive_number(number):

    return number > 0


def is_valid_vat(vat):

    return 0 <= vat <= 0.2