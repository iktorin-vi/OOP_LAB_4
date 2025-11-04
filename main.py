from internet_account import InternetAccount
from notification import UserNotificationService

# --- Завдання 1: Лямбда-вираз та "Делегат" ---
print("\n## Завдання 1: Лямбда-вираз (псевдо-делегат) ##")

def compare_arrays(list1, list2, comparator_delegate):
    """
    Ця функція приймає "делегат" (comparator_delegate)
    і застосовує його до кожної пари елементів з list1 та list2.
    """
    print(f"Виконуємо порівняння з делегатом: {comparator_delegate}")
    results = []
    for x, y in zip(list1, list2):
        results.append(comparator_delegate(x, y))
    return results

arr1 = [1, 10, 30, 99]
arr2 = [2, 10, 25, 100]

print(f"\nМасив 1: {arr1}")
print(f"Масив 2: {arr2}")

# 1. Лямбда-вираз (анонімний метод)
are_equal_lambda = lambda x, y: x == y

# 2. "Виклик через делегат"
results_equal = compare_arrays(arr1, arr2, are_equal_lambda)
print(f"Результат (x == y): {results_equal}")

find_greater_lambda = lambda x, y: x > y
results_greater = compare_arrays(arr1, arr2, find_greater_lambda)
print(f"Результат (x > y): {results_greater}")


# Демонстрація роботи класів
print("\n\n## Завдання 2 і 3: Система подій (Інтернет-послуга) ##")
print("\n--- Моделювання роботи ---\n")

# Створюємо "компонент" (об'єкт, що генерує подію)
my_account = InternetAccount("user_basic", 1000) # Ліміт 1000 MB

# Створюємо "додаток-обробник" і одразу підписуємо його
notifier = UserNotificationService(my_account)

# Моделюємо використання Інтернету
my_account.use_traffic(600)  # Все добре (всього 600)
my_account.use_traffic(300)  # Все добре (всього 900)

print("\n...Наступне використання має викликати подію...")
my_account.use_traffic(250)  # Має спрацювати подія (всього 1150)

# Подія БІЛЬШЕ НЕ спрацює (згідно з оновленою логікою)
my_account.use_traffic(100)  # (всього 1250)


# --- Демонстрація лямбда-обробника ---

premium_account = InternetAccount("user_premium", 200)
notifier_premium = UserNotificationService(premium_account)

# Підписуємо анонімний метод (лямбду)
lambda_handler = lambda sender, args: print(
    f"*** [LAMBDA-ОБРОБНИК]: Акаунт '{args.username}' перевищив ліміт! ***"
)
premium_account.traffic_exceeded.subscribe(lambda_handler)

# Спрацюють обидва обробники
premium_account.use_traffic(250)