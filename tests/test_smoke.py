from concordance_py import concord
from concordance_py import get_desc
from concordance_py import get_product


def test_get_desc_examples():
    out = get_desc(["120600", "854690"], origin="HS5")
    assert out == [
        "Oil seeds; sunflower seeds, whether or not broken",
        "Electrical insulators; other than of glass and ceramics",
    ]


def test_concord_hs_to_naics_mode():
    out = concord(["120600", "854690"], origin="HS", destination="NAICS", dest_digit=6)
    assert out == ["111120", "326199"]


def test_get_product_contains_expected_code():
    out = get_product(
        pattern="manu", origin="NAICS2017", digits=4, type="regex", ignore_case=True
    )
    assert "3111" in out
