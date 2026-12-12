def solution(myString):
    answer = ''
    for l in myString:
        if l == "a" or l == "A":
            answer += "A"
        else:
            answer += l.lower()
    return answer
        