import pytest
from bowling.score import score_frames


def test_all_gutters():
    rolls = ["0"] * 20
    assert score_frames(rolls) == ["0"] * 10


def test_all_open_frames():
    rolls = ["0", "1", "0", "2", "0", "3", "0", "4", "0", "5", "0", "6", "0", "7", "0", "8", "0", "9", "0", "0"]
    assert score_frames(rolls) == ["1", "3", "6", "10", "15", "21", "28", "36", "45", "45"]


def test_all_strikes():
    rolls = ["X"] * 12
    assert score_frames(rolls) == ["30", "60", "90", "120", "150", "180", "210", "240", "270", "300"]


def test_all_spares():
    rolls = ["5", "/"] * 10
    rolls.append("5")
    assert score_frames(rolls) == ["15", "30", "45", "60", "75", "90", "105", "120", "135", "150"]


def test_example_game():
    rolls = ["8", "/", "5", "4", "9", "0", "X", "X", "5", "/", "5", "3", "6", "3", "9", "/", "9", "/", "X"]
    assert score_frames(rolls) == ["15", "24", "33", "58", "78", "93", "101", "110", "129", "149"]


def test_10th_frame_strike_plus_2_bonus_rolls():
    rolls = ["0", "1", "0", "2", "0", "3", "0", "4", "0", "5", "0", "6", "0", "7", "0", "8", "0", "9", "X", "1", "2"]
    assert score_frames(rolls) == ["1", "3", "6", "10", "15", "21", "28", "36", "45", "58"]


def test_10th_frame_spare_plus_1_bonus_roll():
    rolls = ["0", "1", "0", "2", "0", "3", "0", "4", "0", "5", "0", "6", "0", "7", "0", "8", "0", "9", "0", "/", "1"]
    assert score_frames(rolls) == ["1", "3", "6", "10", "15", "21", "28", "36", "45", "56"]


def test_incomplete_game():
    rolls = ["0", "1", "0", "2"]
    assert score_frames(rolls) == ["1", "3"] + ["None"] * 8


@pytest.mark.parametrize("error, rolls", [
    ("Rolls must be a list", ""),
    ("Each roll must be a string", ["1", "2", "3", 4])
])
def test_validation_type_errors(error, rolls):
    with pytest.raises(TypeError) as result:
        score_frames(rolls)
    assert error in str(result.value)


@pytest.mark.parametrize("error, rolls", [
    ("Must have at least 2 rolls to score a frame", ["1"]),
    ("Each roll must be 1 character long", ["10", ""]),
    ("Each roll must be 1 character long", ["10", "9"]),
    ("Each roll must be a digit (not exponent), 'X', 'x', or '/'", ["1", "a"]),
    ("First roll in frame must not be a spare", ["/", "1"]),
    ("First roll in frame must not be a spare", ["1", "2", "X", "/"]),
    ("First roll in frame must not be a spare", ["1", "2", "/", "3"]),
    ("Number of frames must be <= 10", ["0", "0"] * 11),
    ("10th frame must have 2 bonus rolls after a strike", ["X"] * 10),
    ("10th frame must have 2 bonus rolls after a strike", ["X"] * 11),
    ("10th frame must have 1 bonus roll after a spare", ["5", "/"] * 10)
])
def test_validation_value_errors(error, rolls):
    with pytest.raises(ValueError) as result:
        score_frames(rolls)
    assert error in str(result.value)
