import os

os.chdir('2026/1')

def star1(input_file):
    f = open(input_file, "r")
    codes = []
    for line in f:
        code = line.strip()
        # print(code)
        codes.append(code)

    codes.sort()
    # print(codes)
    code_counts = {}
    code_counts.get('foo')
    for code in codes:
        if code in code_counts:
            code_counts[code] = code_counts[code] + 1
        else:
            code_counts[code] = 0

    sorted_counts = dict(sorted(code_counts.items(), key=lambda item: item[1], reverse=True))

    first_three = list(sorted_counts.items())[:3]
    answer = 1
    for count in first_three:
        answer = answer * int(count[0])

    print("answer 1:" + str(answer))

    sorted_counts = dict(sorted(code_counts.items(), key=lambda item: item[1], reverse=False))

    first_three = list(sorted_counts.items())[:3]
    answer2 = 1
    for count in first_three:
        answer2 = answer2 * int(count[0])


    print("answer 2:" + str(answer2))





star1("1.input")