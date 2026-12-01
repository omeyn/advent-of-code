import os

os.chdir('2025/1')

def star1(input_file):
    f = open(input_file, "r")
    reading = 50
    zero_count = 0
    for line in f:
        code = line.strip()
        print(code)
        if code[0] == 'R':
            reading = (reading + int(code[1:])) % 100
        elif code[0] == 'L':
            reading = (reading - int(code[1:])) % 100
        if reading == 0:
            zero_count += 1
        # print(reading)
        
    print(f"Zero count {zero_count}")

def star2(input_file):
    f = open(input_file, "r")
    reading = 50
    print(f"Reading: {reading}")
    zero_count = 0
    for line in f:
        code = line.strip()
        print(code)
        
        if code[0] == 'R':
            raw_reading = reading + int(code[1:])
        elif code[0] == 'L':
            raw_reading = reading - int(code[1:])
            if (raw_reading < 0 and reading > 0):
                zero_count += 1

        print(f"Raw reading: {raw_reading}")
        zero_count += abs(raw_reading) // 100
        reading = raw_reading % 100
        if (reading == 0) and abs(raw_reading) // 100 == 0:
            zero_count += 1

        print(f"Reading: {reading}")
        print(f"Zero count: {zero_count}")
        print("----")
        
    print(f"Final zero count {zero_count}")

# star2("1-test.input")
star2("1.input")