import json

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
