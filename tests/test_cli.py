import json

from splitbill.cli import main


def test_prints_each_share(capsys):
    assert main(["90", "3"]) == 0
    assert capsys.readouterr().out.splitlines() == ["person 1: 30.00", "person 2: 30.00", "person 3: 30.00"]


def test_json_prints_shares_as_a_list(capsys):
    assert main(["90", "3", "--json"]) == 0
    out = capsys.readouterr().out
    assert json.loads(out) == [30.0, 30.0, 30.0]
    assert out == "[30.0, 30.0, 30.0]\n"


def test_json_includes_tip(capsys):
    assert main(["100", "4", "--tip", "15", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == [28.75, 28.75, 28.75, 28.75]
