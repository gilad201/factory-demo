import json

import pytest

from splitbill.cli import main


def test_prints_each_share(capsys):
    assert main(["90", "3"]) == 0
    assert capsys.readouterr().out.splitlines() == ["person 1: 30.00", "person 2: 30.00", "person 3: 30.00"]


def test_json_prints_shares_as_list(capsys):
    assert main(["90", "3", "--json"]) == 0
    out = capsys.readouterr().out
    assert json.loads(out) == [30.0, 30.0, 30.0]
    assert len(out.splitlines()) == 1


def test_json_applies_tip(capsys):
    assert main(["100", "2", "--tip", "15", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == [57.5, 57.5]


def test_plain_output_unchanged_without_json(capsys):
    main(["100", "2", "--tip", "15"])
    assert capsys.readouterr().out.splitlines() == ["person 1: 57.50", "person 2: 57.50"]


def test_names_label_each_share(capsys):
    assert main(["100", "3", "--names", "Ann,Bo,Cy"]) == 0
    assert capsys.readouterr().out.splitlines() == ["Ann: 33.34", "Bo: 33.33", "Cy: 33.33"]


def test_names_are_stripped(capsys):
    main(["90", "3", "--names", "Ann, Bo ,Cy"])
    assert capsys.readouterr().out.splitlines() == ["Ann: 30.00", "Bo: 30.00", "Cy: 30.00"]


@pytest.mark.parametrize("names", ["Ann,Bo", "Ann,Bo,Cy,Di"])
def test_names_count_mismatch_exits_2(capsys, names):
    with pytest.raises(SystemExit) as exc:
        main(["100", "3", "--names", names])
    assert exc.value.code == 2
    err = capsys.readouterr().err
    expected_count = len(names.split(","))
    assert f"--names gives {expected_count} names but PEOPLE is 3" in err


def test_names_with_empty_name_exits_2(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["90", "3", "--names", "Ann,,Cy"])
    assert exc.value.code == 2
    assert "empty" in capsys.readouterr().err


@pytest.mark.parametrize("tip", ["-10", "-0.5"])
def test_negative_tip_exits_2(capsys, tip):
    with pytest.raises(SystemExit) as exc:
        main(["100", "3", "--tip", tip])
    assert exc.value.code == 2
    assert "--tip must not be negative" in capsys.readouterr().err


def test_zero_tip_is_allowed(capsys):
    assert main(["90", "3", "--tip", "0"]) == 0
    assert capsys.readouterr().out.splitlines() == ["person 1: 30.00", "person 2: 30.00", "person 3: 30.00"]


def test_names_do_not_change_json(capsys):
    assert main(["90", "3", "--names", "Ann,Bo,Cy", "--json"]) == 0
    out = capsys.readouterr().out
    assert json.loads(out) == [30.0, 30.0, 30.0]
