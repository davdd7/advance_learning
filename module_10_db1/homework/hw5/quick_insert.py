from typing import Union, List

Number = Union[int, float, complex]


def find_insert_position(array: List[Number], number: Number) -> int:

    pos = len(array) // 2 - 1
    new_pos = None

    while number > array[pos]:
        if pos == new_pos:
            break
        else:
            new_pos, pos = pos, (len(array) + pos) // 2 - 1

    new_pos = None

    while number < array[pos]:
        if pos == new_pos:
            break
        else:
            new_pos, pos = pos, pos // 2

    while array[pos] <= number:
        pos += 1

    return pos


if __name__ == '__main__':
    A: List[Number] = [1, 2, 3, 3, 3, 5]
    x: Number = 4
    insert_position: int = find_insert_position(A, x)
    assert insert_position == 5

    A: List[Number] = [1, 2, 3, 3, 3, 5]
    x: Number = 4
    A.insert(insert_position, x)
    assert A == sorted(A)
