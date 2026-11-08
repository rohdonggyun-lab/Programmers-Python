def solution(n):
    answer = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        answer.append(row)

    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    r = 0
    c = 0
    d = 0

    for num in range(1, n * n + 1):
        answer[r][c] = num

        nr = r + dr[d]
        nc = c + dc[d]

        if nr < 0 or nr >= n or nc < 0 or nc >= n or answer[nr][nc] != 0:
            d = (d + 1) % 4
            nr = r + dr[d]
            nc = c + dc[d]

        r = nr
        c = nc

    return answer