from scripts.normalize.salary import NO_DISPONIBLE, parse_salary


def test_parse_annual_range_returns_average_salary():
    result = parse_salary("38.000–46.000 €")

    assert result.eur_year == 42000
    assert result.origen == "38.000–46.000 €"


def test_parse_k_value_returns_annual_salary():
    result = parse_salary("45k")

    assert result.eur_year == 45000


def test_parse_monthly_salary_annualizes_by_twelve():
    result = parse_salary("3000 €/mes")

    assert result.eur_year == 36000


def test_parse_empty_salary_returns_not_available():
    result = parse_salary("")

    assert result.eur_year == NO_DISPONIBLE


def test_parse_not_available_returns_not_available():
    result = parse_salary("No disponible")

    assert result.eur_year == NO_DISPONIBLE


def test_parse_segun_valia_returns_not_available():
    result = parse_salary("según valía")

    assert result.eur_year == NO_DISPONIBLE


def test_parse_direct_amount_returns_annual_salary():
    result = parse_salary("40000 €")

    assert result.eur_year == 40000


def test_parse_none_returns_not_available():
    result = parse_salary(None)

    assert result.eur_year == NO_DISPONIBLE
