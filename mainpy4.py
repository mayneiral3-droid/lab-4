def check_card(number):
    num_list = [int(d) for d in number.replace(" ", "")]
    if len(num_list) == 15 and number.startswith(('34', '37')):
        card_type = "American Express"
    elif len(num_list) == 16 and number.startswith(('51', '52', '53', '54', '55')):
        card_type = "MasterCard"
    elif len(num_list) in (13, 16) and number.startswith('4'):
        card_type = "Visa"
    else:
        return "Неизвестный тип карты или неверная длина"
    total = 0
    for i, digit in enumerate(reversed(num_list)):
        if i % 2 == 1:
            doubled = digit * 2
            total += doubled if doubled < 10 else doubled - 9
        else:
            total += digit

    if total % 10 == 0:
        return f"Карта {card_type} действительна"
    else:
        return "Недействительная карта"
card_number = input("Введите номер карты: ").strip()
print(check_card(card_number))


