from typing import Union, List

Number = Union[int, float, complex]


def find_insert_position(array: List[Number], number: Number) -> int:

    first = 0
    last = len(array) - 1
    new_pos = None
    pos = (last + first) // 2


    if number < array[first]:
        return 0

    if number > array[last]:
        return len(array) - 1


    while last >= first:
        pos = (last + first) // 2


        if number < array[pos]:
            last = pos - 1
        elif number >= array[pos]:
            first = pos + 1

    return first


if __name__ == '__main__':
    A: List[Number] = [1, 2, 3, 3, 3, 5, 6, 7, 7, 7, 8]
    x: Number = 4
    insert_position: int = find_insert_position(A, x)
    assert insert_position == 5

    A: List[Number] = [1, 2, 3, 3, 3, 5, 6, 7, 7, 7, 8]
    x: Number = 4
    A.insert(insert_position, x)
    assert A == sorted(A)
