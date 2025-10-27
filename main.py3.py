packets = input("Введите последовательность пакетов (0 и 1, не менее 5 символов): ")

if len(packets) < 5:
    print("Ошибка: длина строки должна быть не менее 5 символов.")
    exit()

if not all(c in '01' for c in packets):
    print("Неверный ввод. Используйте только символы '0' и '1'!")
    exit()
total_packets = len(packets)
lost_packets = packets.count('0')
max_loss_streak = 0
current_streak = 0

for c in packets:
    if c == '0':
        current_streak += 1
        if current_streak > max_loss_streak:
            max_loss_streak = current_streak
    else:
        current_streak = 0
loss_percentage = (lost_packets / total_packets) * 100

if loss_percentage <= 1:
    quality = "отличное качество"
elif loss_percentage <= 5:
    quality = "хорошее качество"
elif loss_percentage <= 10:
    quality = "удовлетворительное качество"
elif loss_percentage <= 20:
    quality = "плохое качество"
else:
    quality = "критическое состояние сети"
print(f"Общее количество пакетов: {total_packets}")
print(f"Количество потерянных пакетов: {lost_packets}")
print(f"Длина самой длинной последовательности потерянных пакетов: {max_loss_streak}")
print(f"Процент потерь: {loss_percentage:.1f}%")
print(f"Качество связи: {quality}")




