def convert_currency(budget, exchange_money):
    return budget / exchange_money

money = float(input("Escribe la cantidad de dinero que quieres cambiar: "))
exchange = float(input("Escribe la tasa de cambio: "))

converted_money = convert_currency(money, exchange)

print("Obtendras:", converted_money, "en la moneda del pais")