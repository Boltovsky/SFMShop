from ..main import load_orders_from_file,process_orders,analyze_orders



def process_order_file(input_file, output_file):
    orders_data =load_orders_from_file(input_file)
    proc_orders =process_orders(orders_data)
    stat_orders = analyze_orders(proc_orders)
    with open(output_file, 'w') as output_file:
        output_file.write(f'Обработано заказов: {stat_orders["total_orders"]}\n')
        output_file.write (f'Общая сумма: {stat_orders["total_sum"]} руб.\n')
        output_file.write (f'По статусам: {", ".join([f"{k}: {v}" for k, v in stat_orders["by_status"].items()])}\n')
        output_file.write (f'Уникальных пользователей: {len(stat_orders["unique_users"])}\n')

process_order_file('data/orders.txt', 'data/processed_orders_report.txt')