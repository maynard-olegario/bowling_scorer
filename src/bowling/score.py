STRIKE_CHARS = ["X", "x"]


def validate_input(rolls=[]) -> None:
    """
    Validates list of rolls to be compliant with bowling scoring standards

    Args:
        rolls (list of str): Rolls for game

    Returns:
        None

    Raises:
        TypeError: If rolls is not a list and if list elements are not strings
        ValueError: If rolls or frames are not compliant with bowling scoring standards
    """

    # Validate rolls
    if not isinstance(rolls, list):
        raise TypeError("Rolls must be a list")

    if len(rolls) < 2:
        raise ValueError(f"Must have at least 2 rolls to score a frame.  {len(rolls)=}")

    for r in rolls:
        if not isinstance(r, str):
            raise TypeError(f"Each roll must be a string. Roll: {r}")
        if len(r) != 1:
            raise ValueError(f"Each roll must be 1 character long. Roll: {r}")
        if not r.isdecimal() and r not in STRIKE_CHARS + ["/"]:
            raise ValueError(
                f"Each roll must be a digit (not exponent), 'X', 'x', or '/'. Roll: {r}"
            )

    # Validate frames
    frames = _get_frames(rolls)
    if len(frames) > 10:
        raise ValueError(f"Number of frames must be <= 10. {len(frames)=}")

    for f in frames:
        if f[0] == "/":
            raise ValueError(f"First roll in frame must not be a spare. Frame: {f}")

    # Validate 10th frame
    if len(frames) == 10:
        tenth_frame = frames[9]
        ptr = 0
        while ptr < len(tenth_frame):
            if tenth_frame[0] in STRIKE_CHARS:
                if len(tenth_frame) < 3:
                    raise ValueError(
                        f"10th frame must have 2 bonus rolls after a strike. {tenth_frame=}"
                    )
            if len(tenth_frame) > 1 and tenth_frame[1] == "/":
                if len(tenth_frame) < 3:
                    raise ValueError(
                        f"10th frame must have 1 bonus roll after a spare. {tenth_frame=}"
                    )
            ptr += 1


def _get_frames(rolls=[]) -> list:
    """
    Groups a list of rolls into frames

    Args:
        rolls (list of str): Rolls for game

    Returns:
        A list of lists containing rolls grouped by frame
    """

    frame = []
    frames = []
    left_ptr = 0
    right_ptr = 1
    while left_ptr < len(rolls):
        frame.append(rolls[left_ptr])

        # processing 10th frame
        if len(frames) == 9:

            # check if strike/spare found in 3 rolls of 10th frame
            if set(STRIKE_CHARS + ["/"]).intersection(rolls[left_ptr : left_ptr + 3]):
                if left_ptr + 1 < len(rolls):
                    frame.append(rolls[left_ptr + 1])
                if left_ptr + 2 < len(rolls):
                    frame.append(rolls[left_ptr + 2])
                right_ptr += 2
            else:
                if right_ptr < len(rolls):
                    frame.append(rolls[right_ptr])
        elif rolls[left_ptr] not in STRIKE_CHARS:
            if right_ptr < len(rolls) and rolls[right_ptr]:
                frame.append(rolls[right_ptr])
        else:
            right_ptr = left_ptr
        frames.append(frame)
        left_ptr = right_ptr + 1
        right_ptr = left_ptr + 1

        frame = []
    return frames


def _calc_frame_score(rolls=[]) -> int:
    """
    Calculates score for a single frame.
    For spares, expects next roll is included in rolls.
    For strikes, expects next 2 rolls is included in rolls.

    Args:
        rolls (list of str): Rolls for current frame plus additional rolls after spares or strikes

    Returns:
        An integer for frame's total score

    Raises:
        ValueError: If sum of rolls exceeds 10
    """

    if (
        len(rolls) == 2
        and rolls[0].isdecimal()
        and rolls[1].isdecimal()
        and int(rolls[0]) + int(rolls[1]) > 10
    ):
        raise ValueError(
            f"Sum of digits in a frame must have sum < 10.  Rolls: {rolls}"
        )

    frame_score = prev_r = 0

    for r in rolls:

        if r in STRIKE_CHARS:
            frame_score += 10
        elif r != "/" and int(r):
            frame_score += int(r)
            prev_r = int(r)
        elif r == "/":
            frame_score += 10 - prev_r

    return frame_score


def score_frames(rolls=[]) -> list:
    """
    Calculates the scores for all frames.

    Args:
        rolls (list of str): Rolls for entire game

    Returns:
        A list of integers for each frame's score
    """

    validate_input(rolls)

    left_ptr = 0
    right_ptr = 2
    prev_frame_score = 0
    all_scores = []
    max_last_frame_first_roll_idx = 18
    max_last_frame_last_roll_idx = 20
    while (
        left_ptr <= max_last_frame_first_roll_idx
        and right_ptr <= max_last_frame_last_roll_idx
    ):

        # handle pointers for strikes and spares
        if right_ptr < len(rolls) and rolls[left_ptr] in STRIKE_CHARS:
            right_ptr += 1
        elif right_ptr < len(rolls) and rolls[left_ptr + 1] == "/":
            right_ptr += 1

        # handle incomplete games
        if len(rolls[left_ptr:right_ptr]) == 0:
            all_scores.append("None")
            prev_frame_score = "None"
        else:
            curr_frame_score = _calc_frame_score(rolls[left_ptr:right_ptr])
            total_frame_score = prev_frame_score + curr_frame_score
            all_scores.append(str(total_frame_score))
            prev_frame_score = total_frame_score

        # handle pointers for strikes
        if right_ptr < len(rolls) and rolls[left_ptr] in STRIKE_CHARS:
            left_ptr += 1
            max_last_frame_first_roll_idx -= 1
            max_last_frame_last_roll_idx -= 1
        else:
            left_ptr += 2

        right_ptr = left_ptr + 2

    return all_scores
