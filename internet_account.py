from event import Event
from trafic_arg import TrafficEventArgs


class InternetAccount:
    """
    Клас-компонент, що моделює інтернет-акаунт.
    Він "володіє" подією.
    """

    def __init__(self, username, traffic_limit_mb):
        self.username = username
        self.traffic_limit_mb = traffic_limit_mb
        self.current_traffic_mb = 0

        # Створюємо саму подію (член-подія)
        self.traffic_exceeded = Event()

    def use_traffic(self, mb):
        """Метод, який моделює використання трафіку"""
        print(f"--- Користувач '{self.username}' використовує {mb} MB... ---")

        # Перевірка умови для генерації події
        # Подію генеруємо, тільки якщо ліміт *вже* не був перевищений
        was_over_limit = self.current_traffic_mb > self.traffic_limit_mb
        self.current_traffic_mb += mb
        is_over_limit = self.current_traffic_mb > self.traffic_limit_mb

        if is_over_limit and not was_over_limit and self.traffic_exceeded:
            # Викликаємо метод, що генерує подію,
            # тільки в момент першого перевищення
            self._on_traffic_exceeded()
        elif is_over_limit:
            # Якщо ліміт вже був перевищений, просто фіксуємо
            print(f"--- (Ліміт для '{self.username}' все ще перевищено) ---")

    def _on_traffic_exceeded(self):
        """
        Приватний метод, який готує аргументи
        та "викликає" подію (fire).
        """
        print(f"!!! Увага: '{self.username}' ПЕРЕВИЩИВ ЛІМІТ ({self.traffic_limit_mb} MB) !!!")

        excess = self.current_traffic_mb - self.traffic_limit_mb
        args = TrafficEventArgs(
            user=self.username,
            limit=self.traffic_limit_mb,
            used=self.current_traffic_mb,
            excess=excess
        )

        # "Генеруємо" подію, сповіщаючи всіх підписників
        self.traffic_exceeded.fire(self, args)