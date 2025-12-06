import os

os.chdir('2024/9')

def star1(input_file):
    f = open(input_file, "r")
    input_string = ''
    for line in f:
        input_string = line.strip()

    mode = 'block'
    filename = 0
    disk = []
    for c in input_string:
        if mode == 'block':
            fill = str(filename)
            mode = 'space'
            filename += 1
        elif mode == 'space':
            fill = '.'
            mode = 'block'
        for i in range(int(c)):
            disk.append(fill)

    print(disk)
    compacted = disk.copy()
    for i in range(len(disk)-1, -1, -1):
        # print(f"i {i} value {disk[i]}")
        if has_gaps(compacted):
            # take from end and insert in first .
            a = compacted[i]
            compacted[i] = '.'
            compacted[next_space(compacted)] = a

    print(compacted)

    checksum = 0
    for i in range(len(compacted)):
        if compacted[i] != '.':
            checksum += i * int(compacted[i])
    print(f"checksum {checksum}")

def next_space(disk):
    for i in range(len(disk)):
        if disk[i] == '.':
            return i

    return -1

def has_gaps(disk):
    found_block = False
    for i in range(len(disk)-1, -1, -1):
        if disk[i] == '.':
            if found_block:
                return True
        else:
            found_block = True

    return False


input = "9-test.input"
input = "9.input"

star1(input)
# star2(input)