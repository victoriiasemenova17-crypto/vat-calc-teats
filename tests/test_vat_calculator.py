import re


def _normalize_number(value: str) -> float:
    cleaned = value.replace(",", "").replace("$", "").replace("%", "").strip()
    return round(float(cleaned), 2)

def test_valid_vat_calculations(vat_page, valid_vat_cases):
    assert len(valid_vat_cases) >= 5

    for case in valid_vat_cases:
        (
            vat_page.clear_all_fields()
            .enter_vat_rate(case["vat_rate"])
            .enter_net_price(case["net_price"])
            .click_calculate()
        )

        assert vat_page.is_result_displayed(), f"Результат не отобразился для кейса {case}"
        actual_gross = vat_page.get_parsed_gross_price()
        actual_tax = vat_page.get_parsed_tax_amount()

        assert actual_gross != "", f"Не удалось прочитать Gross Price для кейса {case}"
        assert actual_tax != "", f"Не удалось прочитать Tax Amount для кейса {case}"
        assert _normalize_number(actual_gross) == _normalize_number(case["expected_gross"])
        assert _normalize_number(actual_tax) == _normalize_number(case["expected_tax"])


def test_calculate_net_price_from_gross_and_rate(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .enter_gross_price("120")
        .click_calculate()
    )

    assert vat_page.is_result_displayed()
    assert _normalize_number(vat_page.get_parsed_net_price()) == 100.0
    assert _normalize_number(vat_page.get_parsed_tax_amount()) == 20.0

def test_boundary_zero_vat_rate(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("0")
        .enter_net_price("100")
        .click_calculate()
    )

    assert vat_page.is_result_displayed()
    assert _normalize_number(vat_page.get_parsed_gross_price()) == 100.0
    assert _normalize_number(vat_page.get_parsed_tax_amount()) == 0.0


def test_boundary_zero_net_price(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .enter_net_price("0")
        .click_calculate()
    )

    assert vat_page.is_result_displayed() or vat_page.is_error_displayed()
    if vat_page.is_result_displayed():
        assert _normalize_number(vat_page.get_parsed_gross_price()) == 0.0
        assert _normalize_number(vat_page.get_parsed_tax_amount()) == 0.0


def test_boundary_negative_net_price(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .enter_net_price("-100")
        .click_calculate()
    )

    assert vat_page.is_error_displayed(), "Ожидалось сообщение об ошибке для отрицательной цены"


def test_boundary_large_net_price(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .enter_net_price("1000000000")
        .click_calculate()
    )

    assert vat_page.is_result_displayed()
    assert _normalize_number(vat_page.get_parsed_gross_price()) == 1200000000.0
    assert _normalize_number(vat_page.get_parsed_tax_amount()) == 200000000.0

def test_invalid_input_letters(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("abc")
        .enter_net_price("xyz")
        .click_calculate()
    )

    assert vat_page.is_error_displayed(), "Ожидалась ошибка при вводе букв"


def test_invalid_input_empty_fields(vat_page):
    vat_page.clear_all_fields().click_calculate()

    assert vat_page.is_error_displayed(), "Ожидалась ошибка при отправке пустой формы"


def test_invalid_input_only_one_field_filled(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .click_calculate()
    )

    assert vat_page.is_error_displayed(), "Ожидалась ошибка, если заполнено только одно поле"


def test_invalid_input_too_long_number(vat_page):
    very_long_number = "9" * 35
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .enter_net_price(very_long_number)
        .click_calculate()
    )
    assert vat_page.is_error_displayed() or vat_page.is_result_displayed()

def test_output_format_currency_percent_and_rounding(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("19")
        .enter_net_price("33.33")
        .click_calculate()
    )

    assert vat_page.is_result_displayed()
    result_text = vat_page.get_result_section_text()

    assert "$" in result_text, "В выводе должен присутствовать символ валюты '$'"
    assert "%" in result_text, "В выводе должен присутствовать символ процента '%'"

    gross = vat_page.get_parsed_gross_price()
    tax = vat_page.get_parsed_tax_amount()
    assert re.fullmatch(r"\d+\.\d{2}", gross), f"Ожидалось округление до 2 знаков, получено: {gross}"
    assert re.fullmatch(r"\d+\.\d{2}", tax), f"Ожидалось округление до 2 знаков, получено: {tax}"
    assert _normalize_number(tax) == 6.33
    assert _normalize_number(gross) == 39.66

def test_clear_button_resets_all_inputs(vat_page):
    (
        vat_page.clear_all_fields()
        .enter_vat_rate("20")
        .enter_net_price("250")
        .click_clear()
    )

    assert vat_page.get_vat_rate_value() == ""
    assert vat_page.get_net_price_value() == ""
    assert vat_page.get_gross_price_value() == ""
    assert vat_page.get_tax_amount_value() == ""
