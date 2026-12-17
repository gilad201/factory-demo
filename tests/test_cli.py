import json

from splitbill.cli import main


def test_prints_each_share(capsys):
    assert main(["90", "3"]) == 0
    assert capsys.readouterr().out.splitlines() == ["person 1: 30.00", "person 2: 30.00", "person 3: 30.00"]


def test_json_prints_shares_as_a_list(capsys):
    assert main(["90", "3", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == [30.0, 30.0, 30.0]


def test_json_applies_the_tip(capsys):
    assert main(["80", "2", "--tip", "25", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == [50.0, 50.0]
