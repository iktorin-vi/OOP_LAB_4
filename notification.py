class UserNotificationService:
    """
    Цей клас "слухає" події від InternetAccount.
    Містить метод-обробник.
    """
    def __init__(self, account_to_watch):
        print(f"[Служба сповіщень активована для '{account_to_watch.username}']")
        # Підписуємо метод-обробник на подію
        account_to_watch.traffic_exceeded.subscribe(self.on_traffic_exceeded_handler)

    def on_traffic_exceeded_handler(self, sender, args):
        """
        Це наш обробник. Він має сигнатуру (sender, args).
        """
        print("\n================ [СЛУЖБА СПОВІЩЕНЬ] ================")
        print(f"ПОДІЯ: Перевищення трафіку!")
        print(f"Ініціатор (Sender): {type(sender)} (Користувач: {sender.username})")
        print("--- Аргументи події (Args) ---")
        print(f"  Ліміт:       {args.traffic_limit} MB")
        print(f"  Використано: {args.traffic_used} MB")
        print(f"  Перевищено на: {args.excess_amount} MB")
        print("========================================================\n")