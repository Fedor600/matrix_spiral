import pytest
from matrix import spiral_round
from matrix import parse_matrix

@pytest.mark.parametrize(
        "matrix, expected",
        [
            ([[1]], [1]),
            (
                [[1, 2],
                 [3, 4]],
                 [1, 3,
                  4,
                  2]
            ),
            (
                [
                    [1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]
                ],
                [1, 4, 7,
                8, 9,
                6, 3,
                2,
                5]
            ),
            (   [
                    [10, 20, 30, 40],
                    [50, 60, 70, 80],
                    [90, 100, 110, 120],
                    [130, 140, 150, 160]
                ],
                [10, 50, 90, 130,
                 140, 150, 160,
                 120, 80, 40,
                 30, 20,
                 60, 100,
                 110,
                 70]
            ),
            (
                [
                    [1, 2, 3, 4, 5],
                    [6, 7, 8, 9, 10],
                    [11, 12, 13, 14, 15],
                    [16, 17, 18, 19, 20],
                    [21, 22, 23, 24, 25]
                ],
                [
                    1, 6, 11, 16, 21,
                    22, 23, 24, 25,
                    20, 15, 10, 5,
                    4, 3, 2,
                    7, 12, 17,
                    18, 19,
                    14, 9,
                    8,
                    13
                ]
            )
        ]
)
def test_spiral_round(matrix, expected):
    assert spiral_round(matrix) == expected

@pytest.mark.parametrize(
        "text, expected",
        [
            ("""
            +----+----+
            | 10 | 20 |
            +----+----+
            | 30 | 40 |
            +----+----+
            """,
            [[10, 20],
             [30, 40]])
        ]
)
def test_parse_matrix(text, expected):
    assert parse_matrix(text) == expected

@pytest.mark.parametrize(
        "text, expected",
        [
            ("""
            +-----+-----+-----+-----+
            |  10 |  20 |  30 |  40 |
            +-----+-----+-----+-----+
            |  50 |  60 |  70 |  80 |
            +-----+-----+-----+-----+
            |  90 | 100 | 110 | 120 |
            +-----+-----+-----+-----+
            | 130 | 140 | 150 | 160 |
            +-----+-----+-----+-----+
            """,
           [10, 50, 90, 130,
            140, 150, 160,
            120, 80, 40,
            30, 20,
            60, 100,
            110,
            70])
        ]
)
def test_parse_and_spiral(text, expected):
    matrix = parse_matrix(text)
    result = spiral_round(matrix)

    assert result == expected

def test_empty_matrix():
    assert spiral_round([]) == []