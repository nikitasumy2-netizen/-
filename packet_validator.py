class NetworkPacketValidator:
    def __init__(self, max_payload_size):
        """
        Ініціалізує валідатор з максимальним розміром пакета (у байтах/символах).
        """
        self.max_payload_size = max_payload_size

    def validate_size(self, payload):
        """
        Перевіряє розмір вхідного рядка (пакета).
        """
        if not isinstance(payload, str):
            raise TypeError("Пакет повинен передаватися у вигляді рядка.")

        if len(payload) == 0:
            raise ValueError("Отримано порожній пакет.")

        if len(payload) > self.max_payload_size:
            raise ValueError(f"Розмір пакета ({len(payload)}) перевищує ліміт.")

        return True

    def get_packet_priority(self, packet_type):
        """
        Визначає пріоритет обробки пакета.
        """
        if packet_type == "ALARM":
            return "CRITICAL"
        elif packet_type == "COMMAND":
            return "HIGH"
        else:
            return "LOW"

    def calculate_checksum(self, payload):
        """
        Обчислює контрольну суму пакета (сума ASCII-кодів по модулю 256).
        """
        checksum = sum(ord(char) for char in payload)
        return checksum % 256
