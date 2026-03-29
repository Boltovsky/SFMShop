# # # Задание 1
# # raw_name_1 = "ИВАН"
# # raw_name_2 = "мария"
# # raw_name_3 = "пЕТР"
# # name_1 = raw_name_1.capitalize()
# # name_2 = raw_name_2.capitalize()
# # name_3 = raw_name_3.capitalize()

# # print(name_1, name_2, name_3, sep='\n')
# # # Задание 2
# # price = "1999"
# # print(f'от {price} руб.')
# # # Задание 3
# # name_1 = "  ИВАН  "
# # name_2 = "мария"
# # name_3 = "  пЕТР  "
# # name_4 = "АННА"
# # name_5 = "  олег  "

# # n_1 = name_1.strip().capitalize()
# # n_2 = name_2.strip().capitalize()
# # n_3 = name_3.strip().capitalize()
# # n_4 = name_4.strip().capitalize()
# # n_5 = name_5.strip().capitalize()

# # print(n_1, n_2, n_3, n_4, n_5, sep='\n')

# # price_per_item = 1500.0
# # quantity = 3
# # discount = 0.1
# # total_price = price_per_item * quantity * (1 - discount)
# # rounded_total_price = round(total_price, 2)
# # print(rounded_total_price)


# # # Заказ 1: с обычной скидкой
# # order_1_price = 2000.0
# # order_1_quantity = 2
# # order_1_discount = 0.15
# # price_1 = order_1_price*order_1_quantity
# # discount_1 = price_1*order_1_discount
# # total_price_1 =round (price_1 - discount_1,2)
# # print('Заказ 1:')
# # print('Исходная цена: '+ str(price_1) + ' руб.')
# # print(f'Размер скидки: {discount_1} руб. ')
# # print(f'Итоговая стоимость: {total_price_1} руб.')
# # print()

# # # Заказ 2: без скидки
# # order_2_price = 3000.0
# # order_2_quantity = 1
# # order_2_discount = 0.0
# # price_2 = order_2_price*order_2_quantity
# # discount_2 = price_2*order_2_discount
# # total_price_2 =round (price_2- discount_2,2)
# # print('Заказ 2:')
# # print('Исходная цена: '+ str(price_2) + ' руб.')
# # print(f'Размер скидки: {discount_2} руб. ')
# # print(f'Итоговая стоимость: {total_price_2} руб.')
# # print()

# # # Заказ 3: с большой суммой
# # order_3_price = 5000.0
# # order_3_quantity = 3
# # order_3_discount = 0.2
# # price_3 = order_3_price*order_3_quantity
# # discount_3 = price_3*order_3_discount
# # total_price_3 =round (price_3 - discount_3,2)
# # print('Заказ 3:')
# # print('Исходная цена: '+ str(price_3) + ' руб.')
# # print(f'Размер скидки: {discount_3} руб. ')
# # print(f'Итоговая стоимость: {total_price_3} руб.')

# # order_total = 6000
# # if order_total >= 0:
# #     if order_total > 10000:
# #         discount = 0.15
# #     elif order_total > 5000:
# #         discount = 0.1
# #     else:
# #         discount = 0.05
# #     discount_amount = order_total * discount
# #     print(f'Исходная сумма: {order_total} руб.')
# #     print('Размер скидки: '+ str(discount*100)+' %')
# #     print(f'Размер скидки: {discount_amount} руб.')
# #     print(f'Итоговая стоимость: {order_total - discount_amount} руб.')
# # else:
# #     print('Ошибка: Сумма заказа не может быть отрицательной')

# # price_1 = 500
# # price_2 = 1500
# # price_3 = 800
# # price_4 = 2000
# # price_5 = 1200
# # count = 0
# # max_price = 0
# # max_price_index = 0
# # print('Товары с ценой больше 1000:')
# # for i in range(1, 6):
# #     if i == 1:
# #         price_total =price_1
# #     elif i == 2:
# #         price_total =price_2
# #     elif i == 3:
# #         price_total =price_3
# #     elif i == 4:
# #         price_total =price_4
# #     elif i == 5:
# #         price_total =price_5
# #     if price_total>1000:
# #         count += 1
# #         print('Товар ',i,': ', price_total, ' руб.')
# #         if price_total > max_price:
# #             max_price = price_total
# #             max_price_index = i
# # print('Количество товаров с ценой больше 1000: ', count)
# # print('Товар с максимальной ценой: Товар ', max_price_index , ', цена', max_price, ' руб.')


# # prices = [1500, 2300, 890, 4500, 1200]
# # prices.sort(reverse=True)
# # min_prices = min(prices)
# # max_prices = max(prices)
# # print('Отсортированные цены:', prices)
# # print('Максимальная цена:', max_prices)
# # print('Минимальная цена:', min_prices)


# # carts = []
# # carts.append(["Ноутбук", 50000])
# # carts.append(["Мышь", 1500])
# # carts.append(["Клавиатура", 3000])
# # if len(carts) == 0:
# #     print('Корзина пуста,добавьте товары')
# # else:
# #     print('Корзина после добавления товаров:', carts)
# # if len(carts)!=0:
# #     carts.remove(["Мышь", 1500])  # carts = [item for item in carts if item[0]!="Мышь"] если не знаем цену, то лучше так
# #     print('Корзина после удаления:', carts)
# # else:
# #     print('Корзина пуста,нечего удалять!')
# # if len(carts)!=0:
# #     carts.sort()
# #     print('Корзина после сортировки:', carts)
# # else:
# #     print('Корзина пуста,нечего сортировать!')
# # if len(carts)!=0:
# #     expensive_good = carts[0]
# #     for item in carts:
# #         if item[1]>expensive_good[1]:
# #             expensive_good = item
# #     print('Самый дорогой товар:', expensive_good)
# # else:
# #     print('Корзина пуста,товар не найден!')

# # goods = {'name': 'Ноутбук',
# #          'price': 50000,
# #          'quantity': 5, }
# # goods['quantity'] = 10
# # print(goods.keys())
# # print(goods.values())

# # users = {}
# # goods = {"Ноутбук": {"price": 50000, "category": "Электроника"},
# #     "Мышь": {"price": 1500, "category": "Аксессуары"},
# #     "Клавиатура": {"price": 3000, "category": "Аксессуары"},
# #     "Монитор": {"price": 25000, "category": "Электроника"}}

# # user_id = 'ID_1'
# # user_data = {'name':'Иван',
# #              'email':'ivan@test.com'}
# # users[user_id] = user_data
# # print('Пользователь добавлен:', users[user_id])
# # good_name = 'Ноутбук'
# # if good_name in goods:
# #     price = goods[good_name]['price']
# #     print(f"Цена товара '{good_name}': {price} руб.")
# # visitors = set()
# # visitors.add("user_123")
# # visitors.add("user_456")
# # visitors.add("user_789")
# # visitor = 'user_123'
# # if visitor in visitors:
# #     print(f'Посетитель {visitor} был на сайте: True')
# # else:
# #     print(f'Посетителя {visitor} не было на сайте: False' )

# # coords = (10,20)
# # x,y, = coords
# # coords_place ={coords:'Офис'}
# # place = coords_place[coords]
# # print(f'Координата x: {x}')
# # print(f'Координата y: {y}')
# # print(f'Название места: {place}')

# # coords = {}
# # id_1 = 1
# # coords[id_1] = (55.7558, 37.6173)
# # id_2 = 2
# # coords[id_2] = (59.9343, 30.3351)
# # latitude_1, longitude_1 = coords[id_1]
# # print('Координаты заказа', id_1, ':', coords.get(id_1, 'Не найдено'))
# # print('Широта:', latitude_1)
# # print('Долгота:', longitude_1)
# # unknow_id = 3
# # print('Координаты заказа', unknow_id, ':', coords.get(unknow_id, 'Заказ не найден'))

# # def calculate_discount(price,discount_percent):
# #     return price * (1 - discount_percent / 100)
# # print('Цена товара 1 со скидкой:', calculate_discount(1000, 10))
# # print('Цена товара 2 со скидкой:', calculate_discount(5000, 15))

# # def calculate_order_total(price, quantity, discount):
# #     return (price * quantity) * (1 - discount)

# # def heck_stock_availability(stock_quantity, required_quantity):
# #     if stock_quantity >= required_quantity:
# #         return True
# #     else:
# #         return False

# # def format_order_info(order_id, total):
# #     message = "Заказ #" + str(order_id) + ", Сумма: " + str(total) + " руб."
# #     return message

# # if heck_stock_availability(10,3):
# #     print('Товар доступен: True')

# #     print('Информация о заказе: ', format_order_info(1,calculate_order_total(1000,3,0.1)) )
# # else:
# #     print('Товар не доступен: False')

# # products = ["Ноутбук", "Мышь", "Клавиатура"]

# # with open("data/products.txt", "r") as file:
# #     lines = file.readlines()

# # with open("data/products_with_prices.txt", "w") as file:
# #     for line in lines:
# #         file.write(line.strip()+' - 1000 руб.\n')

# # try:
# #     with open('data/orders.txt', 'r') as file:
# #         lines = file.readlines()
# #         new_count = 0
# #         sum_orders_new = 0
# #         for line in lines:
# #             line = line.strip()
# #             pos_1 = line.find(':')
# #             pos_2 = line.rfind(':')
# #             part_1 = line[:pos_1]
# #             part_2 = line[pos_1+1:pos_2]
# #             part_3 = line[pos_2+1:]
# #             if part_3 == 'новый':
# #                 new_count += 1
# #                 sum_orders_new += int(part_2)

# #     with open('data/processed_orders.txt', 'a') as file:
# #         file.write(
# #             f"Обработано заказов: {new_count}\nОбщая сумма: {sum_orders_new} руб.")
# # except FileNotFoundError:
# #     print("Ошибка: Файл orders.txt  не найден!")

#     # from utils.calculations import calculate_discount
#     # discount1 = calculate_discount(1000, 0.1)
#     # discount2 = calculate_discount(5000, 0.15)

#     # print("Скидка для товара 1:", discount1)
#     # print("Скидка для товара 2:", discount2)

# # from utils.validators import validate_age, validate_email
# # from utils.calculations import calculate_discount, calculate_delivery, calculate_final_price

# # valid_age = validate_age(20)
# # valid_email = validate_email("ivan@test.com")
# # if valid_age and valid_email:
# #      print("Возраст валиден:", valid_age)
# #      print ('Email валиден:', valid_email)
# #      discount = calculate_discount(1000,0.1)
# #      delivery = calculate_delivery(5)
# #      total_price = calculate_final_price(1000, discount, delivery)
# #      print("Итоговая стоимость заказа:", total_price)
# # else:
# #         print("Ошибка валидации!")
# #         if not valid_age:
# #             print("Возраст должен быть не менее 18 лет")
# #         if not valid_email:
# #             print("Некорректный email (должен содержать @ и .)")
# # DISCOUNT_RATE = 0.1
# # def calculate_price_with_discount(price):
# #     return price * (1 - DISCOUNT_RATE)
# # price_with_discount = calculate_price_with_discount(1000)
# # print("Цена со скидкой 10% :", price_with_discount)

# # DISCOUNT_RATE = 0.2
# # price_with_discount = calculate_price_with_discount(1000)
# # print("Цена со скидкой 20%:", price_with_discount)

# # BASE_DISCOUNT = 0.1
# # BASE_DELIVERY_COST = 100

# # def calculate_order_price(price, quantity):
# #     subtotal = price * quantity
# #     discount = subtotal * BASE_DISCOUNT
# #     total = subtotal - discount + BASE_DELIVERY_COST
# #     return total
# # def update_discount(new_discount):
# #     global BASE_DISCOUNT
# #     BASE_DISCOUNT = new_discount
# # def update_discount_local(new_discount):
# #     BASE_DISCOUNT = new_discount
# #     print('Скидка здесь (локальная):', BASE_DISCOUNT*100,'%.')

# # price_order = calculate_order_price(1000, 2)
# # print("Стоимость заказа (скидка 10%):", price_order)
# # update_discount(0.15)
# # price_order = calculate_order_price(1000, 2)
# # print("Стоимость заказа (скидка 15%):", price_order)
# # update_discount_local(0.2)
# # print("Стоимость заказа (скидка 20%):", price_order, "Стоимость заказа не изменилась")


# # def format_product_info(name, price, quantity):
# #     message = f"Товар: {name}, Цена: {price} руб., Количество: {quantity}"
# #     return message
# # products = ["Ноутбук", "Мышь", "Клавиатура"]
# # prod_str = ', '.join(products)
# # print(f'Информация о товаре: {format_product_info("Ноутбук", 50000, 10)}')
# # print(f'Список товаров: {prod_str}')

# # from datetime import datetime, timedelta

# # currently_date = datetime.now()
# # formatted_currently_date = currently_date.strftime('%Y-%m-%d %H:%M:%S')
# # print(f'Текущее время: {formatted_currently_date}')

# # order_time = datetime(2024,1,15,10,0,0)
# # print(f'Дата заказа:{order_time}')
# # delivery_time = datetime(2024,1,18,10,0,0)
# # print(f'Дата доставки:{delivery_time}')

# # difference = (delivery_time - order_time).days
# # print(f'Дней до доставки: {difference}')

# # from datetime import datetime, timedelta
# # def calculate_delivery_date(order_date, delivery_days):
# #     delivery_date = order_date + timedelta(days=delivery_days)
# #     return delivery_date
# # def log_order_creation(order_id, order_time):
# #     order_time = order_time.strftime('%Y-%m-%d %H:%M:%S')
# #     return f'Заказ №{order_id} создан: {order_time}'
# # delivery_date = calculate_delivery_date(datetime(2024,1,15,10,0,0), 3)
# # log_order = log_order_creation(123, datetime.now())
# # print(f'Дата доставки: {delivery_date}')
# # print(log_order)
# # import re

# # text = "Заказ #123, сумма 5000 руб."
# # cleaned = re.sub(r"[^\w\s]", "", text)
# # print(cleaned)
# # text = "Заказ #123 создан"
# # result = re.search(r"#\d+", text)
# # if result:
# #     order_id = result.group()
# #     print("ID заказа:", order_id)

# import re

# def validate_email(email):
#     pattern = r".+@.+\..+"
#     return re.match(pattern, email) is not None
# email1 = 'ivan@example.com'
# email2 = 'invalid'
# email3 ='test@'
# print(validate_email(email1))
# print(validate_email(email2))
# print(validate_email(email3))

# def validate_email_regex(email):
#     pattern = r".+@.+\..+"
#     return re.match(pattern, email) is not None
# def validate_phone_regex(phone):
#     pattern  = r"\+7[\s\d-]+"
#     return re.match(pattern, phone) is not None
# def clean_input(text):
#     return re.sub(r"[^\w\s.,!?-]", "", text)
# def extract_email_from_text(text):
#     result =re.search( r"\S+@\S+\.\S+", text)
#     if result:
#         return result.group()

#     return None

# email = 'ivan@test.com'
# phone = "+7 999 123-45-67"
# text1 = "Заказ #123!!! Сумма: 5000 руб."
# text2 = "Свяжитесь с нами: support@example.com для помощи"
# print('Email валиден:', validate_email(email))
# print('Ноутбук валиден:', validate_phone_regex(phone))
# print('Очищенный текст:', clean_input(text1)) #отличается от ожидаемого результата 'Очищенный текст: Заказ 123 Сумма 5000 руб.' В нем почему от нет знака !, хотя в патерне он указан
# print('Извлеченный email:', extract_email_from_text(text2))


# ЗАДАЧИ ПО ОСНОВАМ PYTHON


# def load_orders_from_file(filename):
#     list_orders = []
#     try:
#         with open(filename,'r') as file:
#             for line in file:
#                 order = line.strip()
#                 if not order:
#                     continue
#                 parts = order.split(':')

#                 if len(parts) == 4:
#                     list_orders.append(order)

#             return list_orders
#     except FileNotFoundError:
#         print(f"Файл {filename} не найден")
#         return []
#     except Exception as e:
#         print(f"Ошибка при чтении файла {filename}: {e}")
#         return []

# def calculate_order_total(price, discount_rate):
#     total_price = price * (1 - discount_rate)
#     return round(total_price,2)

# def get_discount_by_total(total):
#     if total <= 0:
#         return 0
#     elif total > 10000:
#         return 0.15
#     elif total > 5000:
#         return 0.10
#     else:
#         return 0.05

# def process_orders(orders_data):
#     orders_list =[]
#     for order in orders_data:
#         if not order:
#             continue
#         try:
#             order_parts = order.split(':')
#             # if len(order_parts) != 4: # На самом деле лишняя проверка так как load_orders_from_file уже отсеивает не правильный формат заказа)
#             #     print(f"Неверный формат заказа: {order}")
#             #     continue

#             order_id = order_parts[0]
#             status = order_parts[2]
#             user = order_parts[3]

#             amount = int(order_parts[1])


#             discount = get_discount_by_total(amount)
#             final_total = calculate_order_total(amount, discount)
#             order_dict = {
#                 "order_id": order_id,
#                 "total": final_total,
#                 "status": status,
#                 "user": user
#             }
#             orders_list.append(order_dict)
#         except ValueError:
#             print(f"Неверный формат цены заказа: {order}")
#             continue
#         except Exception as e:
#             print(f"Ошибка при обработке заказа {order}: {e}")
#             continue
#     return orders_list

# def analyze_orders(processed_orders):
#     stats = {
#     "total_orders": 0,
#     "total_sum": 0,
#     "by_status": {},
#     "unique_users": set()
# }
#     for order in processed_orders:
#         stats["total_orders"] += 1
#         stats["total_sum"] += order["total"]
#         if order["status"] not in stats["by_status"]:
#             stats["by_status"][order["status"]] = 0
#         stats["by_status"][order["status"]] += 1
#         stats["unique_users"].add(order["user"])
#     stats["unique_users"] = list(stats["unique_users"])
#     return stats
# fmodels.product import Product
# fmodels.user import User
# fmodels.order import Order

# laptop = Product("Ноутбук", -50000, 10)
# laptop.sell(100)
# order = Order('Иван', [], 1, 50000)


# print(user.get_info())
# print(order.calculate_total())
# class Animal:
#     # def make_sound(self):
#     #     raise NotImplementedError('Звук животного')
#     pass
# class Dog(Animal):
#     def make_sound(self):
#         return "Гав-гав"
# class Cat(Animal):
#     def make_sound(self):
#         return "Мяу-мяу"


# animals = [Dog(), Cat()]
# for animal in animals:
#     print(animal.make_sound())

# fmodels.payment import CardPayment, PayPalPayment

# payments = [CardPayment(1000, "1234567890123456"), PayPalPayment(2000, "user@paypal.com")]
# for payment in payments:
#     print(payment.process_payment())

# fmodels.product import Product
# fmodels.order import Order
# fmodels.user import User
# fmodels.exceptions import NegativePriceError, InsufficientStockError, InvalidOrderError


# try:
#     product = Product("Ноутбук", -5000, 10)
# except NegativePriceError as e:
#     print(f"Ошибка валидации: {e}")

# try:
#     product = Product("Ноутбук", 50000, 10)
#     product.sell(100)
# except InsufficientStockError as e:
#     print(f"Ошибка бизнес-логики: {e}")

# try:
#     user = User("Иван", "ivan@test.com")
#     order = Order(user, [], 1,5000)
# except InvalidOrderError as e:
#     print(f"Ошибка бизнес-логики: {e}")
# def divide(a,b):
#     try:
#        return f'Результат: {a/b}'
#     except ZeroDivisionError:
#         return f'Ошибка: Деление на ноль!'
#     except TypeError:
#         return f'Ошибка: Неверный тип данных!'
# print(divide(10,2))
# print(divide(1,0))
# print(divide(1,'0'))
# try:
#     c = int(input())/int(input())
#     print(c)
# # except TypeError:
# #     print('Chislo')
# except Exception as e:
#     print('Ошибка:',e)
# from models.product import Product
# from models.user import User
# from models.order import Order
# from models.payment import CardPayment, PayPalPayment
# from models.exceptions import ValidationError, BusinessLogicError, InvalidOrderError


# def process_order_system():
#     # Создание пользователя
#     try:
#         user = User("Иван", "ivan@test.com")
#     except ValidationError as e:
#         print(f"Ошибка валидации: {e}")
#         return

#     # Создание товаров
#     try:
#         product1 = Product("Ноутбук", 50000, 2)
#         product2 = Product("Мышь", 1500, 3)
#     except ValidationError as e:
#         print(f"Ошибка валидации: {e}")
#         return

#     # Создание заказа
#     try:
#         order = Order(user, [product1, product2], 1)
#         print(f"Общая стоимость заказа: {order.calculate_total()} руб.")
#     except BusinessLogicError as e:
#         print(f"Ошибка бизнес-логики: {e}")
#         return

#     # Создание и обработка платежей
#     payments = [
#         CardPayment(1000, "1234567890123456"),
#         PayPalPayment(2000, "test@paypal.com")
#     ]

#     for payment in payments:
#         print(payment.process_payment())

#     # Сортировка товаров
#     sorted_products = sorted([product1, product2])
#     for product in sorted_products:
#         print(product)

#     # Демонстрация магических методов
#     print(product1)
#     print(repr(product1))
#     print(order)

#     # Сравнение товаров
#     product3 = Product("Ноутбук", 50000, 1)
#     print(product1 == product3)
#     print(product1 < product2)

#     # Обработка ошибки set_price
#     try:
#         product1.set_price(-1000)
#     except ValidationError as e:
#         print(f"Ошибка валидации: {e}")

#     # Добавление товара в заказ
#     try:
#         product4 = Product("Клавиатура", 3000, 5)
#         order.add_product(product4)
#         print(f"Обновленная стоимость: {order.calculate_total()} руб.")
#         print(order)
#     except BusinessLogicError as e:
#         print(f"Ошибка бизнес-логики: {e}")

#     # Инкапсуляция CardPayment
#     card_payment = CardPayment(5000, "1234567812345678")
#     print(card_payment.process_payment())

#     # Инкапсуляция User
#     print(user.get_email())

#     # Валидация email
#     try:
#         bad_user = User("Петр", "petr-email.ru")
#     except ValidationError as e:
#         print(f"Ошибка валидации: {e}")

#     # Пустой заказ
#     try:
#         empty_order = Order(user, [], 999)
#     except InvalidOrderError as e:
#         print(f"Ошибка бизнес-логики: {e}")


# process_order_system()

# class A:
#     def greet(self):
#         print("A")
#         super().greet()

# class B:
#     def greet(self):
#         print("B")
#         super().greet()

# class C(A, B):
#     def greet(self):
#         print("C")
#         super().greet()

# class D(B, A):
#     def greet(self):
#         print("D")
#         super().greet()

# c = C()
# d = D()

# print("C:")
# c.greet()
# print("D:")
# d.greet()

# class Time:
#     def __init__(self, hours, minutes):
#         self.hours = hours
#         self.minutes = minutes
#     @classmethod
#     def from_string(cls, time_str):
#         hours,minutes =  time_str.split(':')
#         return cls(hours,minutes)
#     @classmethod
#     def from_minutes(cls, total_minutes):
#         hours= total_minutes//60
#         minutes = total_minutes - hours*60
#         return cls(hours,minutes)
#     def __str__(self):
#         return f'{self.hours}:{self.minutes}'
# t1 = Time(14, 30)
# t2 = Time.from_string("14:30")
# t3 = Time.from_minutes(870)
# print(t1)
# print(t2)
# print(t3)

# def add_task(task, tasks=None):
#     tasks = []
#     tasks.append(task)
#     return tasks

# print(add_task("Buy milk"))
# print(add_task("Walk dog"))
# print(add_task("Read book", ["Existing"]))

# tasks = ["Clean room"]
# print(add_task("Cook dinner", tasks))
# print(tasks)

# from abc import ABC, abstractmethod


# class DataBase(ABC):
#     @abstractmethod
#     def conect(self):
#         pass
#     @abstractmethod
#     def execute(self,query):
#         pass
#     def execute_many(self,queries):
#         queries = []
#         for query in queries:
#             result = self.execute(query)
#             queries.append(result)
#             return queries

# class PostgreSQL(DataBase):
#     def connect(self):
#         return f'Соединение выполнено'
#     def execute(self, query):
#         return f'Запрос выполнен: {query}'

#     @classmethod
#     def from_config(cls, config_file):
#         config = {}
#         with open(config_file, 'r') as f:
#             for line in f:
#                 key, value = line.strip().split('=')
#                 config[key] = value
#         return cls(**config)

# class X:
#     def show(self):
#         print("X")
#         super().show()

# class Y:
#     def show(self):
#         print("Y")

# class Z(X, Y):
#     def show(self):
#         print("Z")
#         super().show()

# z = Z()
# z.show()
# def return_dict(s):
#     lst = s.lower().split()
#     dic = {}
#     for i in lst:
#         dic[i] = lst.count(i)
#     return dic


# lst = [1, 2, 3]
# lst.append(4)
# print(lst.pop(1))
# def outer(x):
#     def inner(y):
#         return x + y
#     return inner

# func = outer(10)
# print(func(5))
# print(outer(20)(30))

# class Person:
#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return f"Person: {self.name}"

#     def __repr__(self):
#         return f"Person('{self.name}')"

# p = Person("Alice")
# print(p)
# print(repr(p))
# print(str(p))
# class A:
#     def method(self):
#         return "A"

# class B(A):
#     def method(self):
#         return "B" + super().method()

# class C(A):
#     def method(self):
#         return "C" + super().method()

# class D(B, C):
#     def method(self):
#         return "D" + super().method()

# print(D().method())
# try:
#     raise ValueError("ошибка")
# except ZeroDivisionError:
#     print("ZeroDivision")
# except ValueError as e:
#     print(f"ValueError: {e}")
#     raise
# except Exception:
#     print("Exception")
# finally:
#     print("finally")
A = {1: '1',
     1.0: '2',
     True: '3'}
print(A)
class A:
    pass
class B:
    pass
class C(A, B):
    pass    
class D(B,A):
    pass
class E(C,D):
    pass
e = E()
print(e.mro())