def spiral_round(matrix: list[list[int]]) -> list[int]:
    soasq = len(matrix) # soasq - от английского side of a square

    if soasq == 0:
        return []

    result = []

    i, j = 0, 0
    direction = 0

    for c in range(soasq * soasq):
        result.append(matrix[i][j])

        if direction == 0:
            if i == (soasq - j - 1):
                direction = 1

        elif direction == 1:
            if j == i:
                direction = 2

        elif direction == 2:
            if i == soasq - j - 1:
                direction = 3

        else:
            if j == i + 1:
                direction = 0

        if direction == 0:
            i += 1
        elif direction == 1:
            j += 1
        elif direction == 2:
            i -= 1
        else:
            j -= 1

    return result 

def parse_matrix(text: str) -> list[list[int]]:
    square_matrix = []

    for line in text.splitlines():
        line = line.strip()
        
        if not line.startswith("|"):
            continue
        row = [
            int(value.strip())
            for value in line.strip("|").split("|")
        ]

        square_matrix.append(row)
    return square_matrix


