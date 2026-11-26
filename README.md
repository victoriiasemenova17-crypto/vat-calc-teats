# Автотесты онлайн-калькулятора НДС (Selenium + pytest)

Набор UI-автотестов на Python для проверки работы онлайн-калькулятора НДС:  
**https://www.calculator.net/vat-calculator.html**

Проект реализован с использованием паттерна **Page Object**, явных ожиданий **WebDriverWait** (без `time.sleep()`) и независимых тестов.

---

## Структура проекта

```text
vat-calculator-tests/
├── pages/
│   ├── base_page.py              # Базовый класс с обёртками WebDriverWait
│   └── vat_calculator_page.py    # Page Object страницы калькулятора НДС
├── tests/
│   └── test_vat_calculator.py    # Набор автотестов
├── data/
│   └── vat_cases.json            # Тестовые данные (5 наборов для корректного расчёта)
├── utils/
│   └── driver_factory.py         # Фабрика WebDriver (Chrome / Firefox)
├── conftest.py                   # Фикстуры pytest
├── requirements.txt              # Зависимости проекта
└── README.md                     # Документация
```

---

## Требования

- Python 3.10+
- Установленный браузер **Google Chrome** или **Mozilla Firefox**
- Selenium 4 автоматически подтягивает нужный драйвер через встроенный Selenium Manager

---

## Установка и запуск

1. Распакуйте архив и перейдите в папку проекта:
   ```bash
   cd vat-calculator-tests
   ```

2. (Рекомендуется) Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Запустите все тесты одной командой:
   ```bash
   pytest -v
   ```

   Для запуска в Firefox:
   ```bash
   pytest -v --browser=firefox
   ```

---

## Описание тестовых сценариев

1. **Корректный расчёт**
   - `test_valid_vat_calculations` — проверка расчёта Gross Price и Tax Amount на 5 наборах данных из `data/vat_cases.json` (20% от 100, 10% от 500, 18% от 250, 5% от 1000, 15% от 80).
   - `test_calculate_net_price_from_gross_and_rate` — обратный расчёт Net Price и Tax Amount по Gross Price и ставке НДС.

2. **Граничные значения**
   - `test_boundary_zero_vat_rate` — ставка НДС `0%`.
   - `test_boundary_zero_net_price` — исходная цена `0`.
   - `test_boundary_negative_net_price` — отрицательная цена (`-100`).
   - `test_boundary_large_net_price` — большое число (`1 000 000 000`).

3. **Неверный ввод**
   - `test_invalid_input_letters` — ввод букв (`abc`, `xyz`).
   - `test_invalid_input_empty_fields` — отправка полностью пустой формы.
   - `test_invalid_input_only_one_field_filled` — заполнение только одного поля.
   - `test_invalid_input_too_long_number` — ввод числа из 35 цифр.

4. **Проверка формата вывода**
   - `test_output_format_currency_percent_and_rounding` — проверка наличия символов `$`, `%` и округления до 2 знаков после запятой (`19%` от `33.33` -> налог `6.33`, итог `39.66`).

5. **Поведение кнопки Clear**
   - `test_clear_button_resets_all_inputs` — проверка, что кнопка `Clear` очищает все 4 поля ввода.
