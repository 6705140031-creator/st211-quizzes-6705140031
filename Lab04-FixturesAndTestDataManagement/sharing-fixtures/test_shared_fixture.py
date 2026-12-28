# Student: Min Thu Kha | Student ID: 6705140031
def test_empty_account_fixture_starts_at_zero(empty_account):
    assert empty_account.balance == 0


def test_funded_account_fixture_has_balance(funded_account):
    assert funded_account.balance == 500


def test_sample_products_fixture_has_distinct_skus(sample_products):
    skus = [product["sku"] for product in sample_products]
    assert skus == ["A1", "B2"]
