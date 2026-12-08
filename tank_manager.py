class TankLevelManager:
    def __init__(self, max_volume):
        """
        Ініціалізує резервуар (об'єм у літрах). Початковий об'єм завжди 0.
        """
        self.max_volume = max_volume
        self.current_volume = 0.0

    def add_fluid(self, amount):
        """
        Додає задану кількість літрів у резервуар.
        """
        if not isinstance(amount, (int, float)):
            raise TypeError("Об'єм має бути числовим значенням.")
        if amount <= 0:
            raise ValueError("Не можна додати нуль або від'ємний об'єм.")

        new_volume = self.current_volume + amount
        if new_volume > self.max_volume:
            raise ValueError("Аварія: переповнення резервуара!")

        self.current_volume = new_volume
        return self.current_volume

    def get_pump_status(self):
        """
        Повертає статус безпеки для насоса.
        """
        fill_percentage = (self.current_volume / self.max_volume) * 100

        if fill_percentage == 0:
            return "DRY_RUN_ALARM"  # Бак порожній, зупинити відкачування
        elif fill_percentage > 90:
            return "OVERFILL_ALARM"  # Майже повен, зупинити накачування
        else:
            return "SAFE_TO_OPERATE"  # Нормальний рівень

    def liters_to_gallons(self, liters):
        """
        Конвертує літри в галони (США).
        """
        return round(liters * 0.264172, 2)
