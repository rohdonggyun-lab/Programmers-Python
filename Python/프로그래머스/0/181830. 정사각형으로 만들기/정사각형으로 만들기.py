def solution(arr):
    rows = len(arr)
    cols = len(arr[0])

    if rows > cols:
        for i in range(rows):
            for j in range(rows - cols):
                arr[i].append(0)

    elif cols > rows:
        for i in range(cols - rows):
            new_row = []
            for j in range(cols):
                new_row.append(0)
            arr.append(new_row)

    return arr