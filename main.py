# Модель: Туризм: Розподіл завантаження номерів у готелі (на прикладі Marriott, Hyatt)
# Автор: Антонов В. В., група АІ-235

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/calculate', methods=['GET'])
def calculate():
    # Отримуємо параметри з URL-запиту з безпечними значеннями за замовчуванням
    # Приклад запиту: /calculate?demand=110&overbooking=15&mode=comfort
    demand = float(request.args.get('demand', 100))
    overbooking = float(request.args.get('overbooking', 15))
    mode = request.args.get('mode', 'comfort').lower()

    # Конфігурація параметрів готелю залежно від обраного режиму (твого варіанту)
    if mode == 'comfort':
        c = 250   # ціна за номер (USD)
        w = 150   # штраф за відмову при овербукінгу (USD)
        n = 100   # загальна місткість готелю (кількість номерів N)
    else:         # режим eco
        c = 120
        w = 70
        n = 130

    # Математичні формули моделі з ЛР3-ЛР4:
    # 1. Фактичний заїзд: A(t) = min(demand + overbooking, N)
    actual_check_in = min(demand + overbooking, n)
    
    # 2. Кількість вимушених відмов через переповнення: R(t) = max(0, demand + overbooking - N)
    refusals = max(0, demand + overbooking - n)
    
    # 3. Розрахунок очікуваного доходу готелю: Z = C * A(t) - W * R(t)
    expected_income = c * actual_check_in - w * refusals

    # Повертаємо відповідь у форматі JSON
    return jsonify({
        "developer": "Antonov V. V.",
        "group": "AI-235",
        "selected_mode": mode,
        "inputs": {
            "demand": demand,
            "overbooking_level": overbooking,
            "hotel_capacity_N": n
        },
        "results": {
            "actual_check_in": actual_check_in,
            "overbooking_refusals": refusals,
            "expected_income_USD": expected_income
        }
    })

if __name__ == '__main__':
    # Запуск сервера на порту 5001
    app.run(host='127.0.0.1', port=5001)
