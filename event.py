class Event:
    """
    Проста реалізація C# 'event' у Python.
    Керує списком підписників (handler-ів).
    """
    def __init__(self):
        self._handlers = [] # Список "делегатів" (функцій-обробників)

    def subscribe(self, handler):
        """Підписати обробник на подію (аналог +=)"""
        if handler not in self._handlers:
            self._handlers.append(handler)

    def unsubscribe(self, handler):
        """Відписати обробник (аналог -=)"""
        if handler in self._handlers:
            self._handlers.remove(handler)

    def fire(self, sender, args):
        """
        "Викликати" подію.
        Викликає всі підписані обробники з однаковою сигнатурою.
        """
        for handler in self._handlers:
            handler(sender, args)