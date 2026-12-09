"""
Лабораторна робота № 9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування ПЗ з використанням Pytest
Варіант: 3
Виконав: Малінічева Альона Владиславівна
Група: СУ-51
Форма навчання: денна
"""

import pytest
from tank_manager import TankLevelManager


# ==============================================================================
# Завдання 2.1. Базові тести

def test_basic_functionality():
    manager = TankLevelManager(1000)
    assert manager.liters_to_gallons(10) == 2.64


# ==============================================================================
# Завдання 2.2. Перевірка винятків

def test_invalid_type_raises_error():
    manager = TankLevelManager(1000)
    with pytest.raises(ValueError):
        manager.add_fluid(-50)


def test_invalid_value_raises_error():
    manager = TankLevelManager(1000)
    with pytest.raises(ValueError):
        manager.add_fluid(1500)


# ==============================================================================
# Завдання 2.3. Параметризація

@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        (0, 0.0),
        (100, 26.42),
        (50, 13.21),
    ],
)
def test_with_parametrize(input_value, expected_result):
    manager = TankLevelManager(1000)
    assert manager.liters_to_gallons(input_value) == expected_result


# ==============================================================================
# Завдання 2.4. Використання фікстур

@pytest.fixture
def empty_tank():
    """Фікстура створює порожній резервуар місткістю 500 літрів."""
    return TankLevelManager(500)


def test_scenario_1_with_fixture(empty_tank):
    assert empty_tank.get_pump_status() == "DRY_RUN_ALARM"


def test_scenario_2_with_fixture(empty_tank):
    empty_tank.add_fluid(200)
    assert empty_tank.get_pump_status() == "SAFE_TO_OPERATE"


def test_scenario_3_with_fixture(empty_tank):
    empty_tank.add_fluid(480)
    assert empty_tank.get_pump_status() == "OVERFILL_ALARM"
