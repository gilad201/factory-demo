import pytest

from splitbill import split_bill, with_tip


def test_an_even_split():
    assert split_bill(9000, 3) == [3000, 3000, 3000]


def test_an_uneven_split_gives_the_extra_cents_to_the_first_people():
    assert split_bill(10000, 3) == [3334, 3333, 3333]
    assert split_bill(1000, 3) == [334, 333, 333]
    assert split_bill(5, 3) == [2, 2, 1]


def test_shares_always_add_up_to_the_total():
    for total in range(200):
        for people in range(1, 9):
            assert sum(split_bill(total, people)) == total


def test_tip_is_added_and_rounded():
    assert with_tip(10000, 15) == 11500
    assert with_tip(999, 12.5) == 1124


def test_nobody_pays_is_an_error():
    with pytest.raises(ValueError):
        split_bill(1000, 0)
