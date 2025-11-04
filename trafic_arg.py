class TrafficEventArgs:
    """
    Клас-аргумент для події 'traffic_exceeded'.
    Аналог public class TrafficEventArgs : EventArgs з C#.
    """
    def __init__(self, user, limit, used, excess):
        self.username = user
        self.traffic_limit = limit
        self.traffic_used = used
        self.excess_amount = excess