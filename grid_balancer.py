class PowerGridBalancer:
    def __init__(self, base_capacity_kw):
        """
        Ініціалізує мережу з базовою потужністю генерації (у кіловатах).
        """
        self.base_capacity = base_capacity_kw

    def calculate_deficit(self, current_load_kw):
        """
        Розраховує дефіцит енергії. Якщо споживання менше базової потужності, дефіцит = 0.
        """
        if not isinstance(current_load_kw, (int, float)):
            raise TypeError("Навантаження має бути числом.")
        if current_load_kw < 0:
            raise ValueError("Навантаження не може бути від'ємним.")

        deficit = current_load_kw - self.base_capacity
        if deficit > 0:
            return deficit
        return 0.0

    def get_grid_status(self, current_load_kw):
        """
        Оцінює загальний стан мережі на основі навантаження.
        """
        load_percentage = (current_load_kw / self.base_capacity) * 100

        if load_percentage > 120:
            return "BLACKOUT_WARNING"  # Ризик каскадного відключення
        elif load_percentage > 100:
            return "DEFICIT"  # Потрібні резервні генератори
        else:
            return "STABLE"  # Потужності вистачає

    def kw_to_mw(self, kw_value):
        """
        Конвертує кіловати (кВт) у мегавати (МВт).
        """
        return kw_value / 1000
