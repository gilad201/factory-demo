import pytest

from splitbill import round_up, split_bill, with_tip


def test_an_even_split():
    assert split_bill(9000, 3) == [3000, 3000, 3000]


def test_an_uneven_split_gives_the_extra_cents_to_the_first_people():
    assert split_bill(10000, 3) == [3334, 3333, 3333]
    assert split_bill(1001, 4) == [251, 250, 250, 250]
    assert split_bill(2, 3) == [1, 1, 0]


def test_tip_is_added_and_rounded():
    assert with_tip(10000, 15) == 11500
    assert with_tip(999, 12.5) == 1124


def test_round_up_goes_to_the_next_step_and_keeps_exact_multiples():
    assert round_up(3334, 5) == 3335
    assert round_up(3301, 100) == 3400
    assert round_up(3330, 10) == 3330
    assert round_up(0, 5) == 0


def test_nobody_pays_is_an_error():
    with pytest.raises(ValueError):
        split_bill(1000, 0)
