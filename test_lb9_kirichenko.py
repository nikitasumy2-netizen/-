"""
Лабораторна робота №9 з дисципліни "Програмування на мові Python"
Тема роботи:  Автоматизоване тестування з використанням Pytest.
Варіант: Лаб.робота 1 ІДЗ 6
Виконав: Кіріченко Нікіта Олександрович
Група: Су-51
Форма навчання: <денна>
"""

# Завдання подаються на перевірку оформленими у вигляді окремих функцій.
# Функція може виконувати будь-які дії згідно з завданням, читати дані з консолі, виводити дані в консоль, приймати на вхід аргументи або повертати результат через return

import pytest
from temperature_processor import TemperatureProcessor


# 2.1. Базові тести
def test_process_sensor_data_basic():
    tp = TemperatureProcessor(12, 30)
    res = tp.process_sensor_data(24)
    assert res == 24.0
    assert isinstance(res, float)


# 2.2. Перевірка винятків
def test_process_sensor_data_type_error():
    tp = TemperatureProcessor(12, 30)
    with pytest.raises(TypeError):
        tp.process_sensor_data("двадцять чотири")


def test_process_sensor_data_value_error():
    tp = TemperatureProcessor(12, 30)
    with pytest.raises(ValueError):
        tp.process_sensor_data(-300)


# 2.3. Параметризація
@pytest.mark.parametrize(
    "c_temp, f_temp",
    [
        (0, 32.0),
        (100, 212.0),
        (-40, -40.0),
        (30, 86.0),  # кратно 6 для ІДЗ 6
    ],
)
def test_celsius_to_fahrenheit(c_temp, f_temp):
    tp = TemperatureProcessor(12, 30)
    assert tp.celsius_to_fahrenheit(c_temp) == f_temp


# 2.4. Використання фікстур
@pytest.fixture
def climate_processor():
    return TemperatureProcessor(min_temp=15, max_temp=25)


def test_relay_heater_on(climate_processor):
    assert climate_processor.get_relay_status(12) == "HEATER_ON"


def test_relay_cooler_on(climate_processor):
    assert climate_processor.get_relay_status(30) == "COOLER_ON"


def test_relay_off(climate_processor):
    assert climate_processor.get_relay_status(24) == "OFF"