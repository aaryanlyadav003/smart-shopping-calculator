def convert_to_base(quantity, unit):
    """
    Converts quantity to base unit:
    kg -> g
    l  -> ml
    """
    if unit == "kg":
        return quantity * 1000
    elif unit == "g":
        return quantity
    elif unit == "l":
        return quantity * 1000
    elif unit == "ml":
        return quantity
    else:
        raise ValueError("Invalid unit")


def auto_unit(quantity, base_unit):
    """
    Automatically converts base unit to best readable unit
    g  -> kg
    ml -> l
    """
    if base_unit == "g":
        if quantity >= 1000:
            return quantity / 1000, "kg"
        return quantity, "g"

    if base_unit == "ml":
        if quantity >= 1000:
            return quantity / 1000, "l"
        return quantity, "ml"


def calculate_quantity(given_price, given_quantity, unit, money_to_pay):
    """
    Forward calculation:
    How much quantity for given money
    """
    base_quantity = convert_to_base(given_quantity, unit)

    unit_price = given_price / base_quantity
    final_quantity = money_to_pay / unit_price

    base_unit = "g" if unit in ["kg", "g"] else "ml"
    return auto_unit(final_quantity, base_unit)


def calculate_price(given_price, given_quantity, unit, wanted_quantity):
    """
    Reverse calculation:
    How much price for given quantity
    """
    base_quantity = convert_to_base(given_quantity, unit)
    unit_price = given_price / base_quantity

    wanted_base = convert_to_base(wanted_quantity, unit)
    final_price = wanted_base * unit_price

    base_unit = "g" if unit in ["kg", "g"] else "ml"
    converted_qty, converted_unit = auto_unit(wanted_base, base_unit)

    return final_price, converted_qty, converted_unit
