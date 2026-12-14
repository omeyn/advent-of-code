import os
import re

os.chdir('2026/4')

def star1(input_file):
    f = open(input_file, "r")
    codes = []
    for line in f:
        codes.append(line.strip())


# EXAMPLES

# rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???


    total = 0
    for code in codes:
        # print(f"Starting code {code}")

        # special cases - all ? or no ? or only ? and a single other letter
        jumble=set(code)
        fixed = ''
        cost = 0
        if '?' not in jumble:
            # no ? means just shortest repeating pattern
            # make a pattern of first 2, then 3, then 4 etc letters, repeat pattern so that length is greater or equal to target
            # if target is subset of or equal to generated then we have match
            for i in range(1, len(code)+1):
                pattern = code[0:i]
                sample = pattern * (len(code) // len(pattern) + 1)
                # print(f"looking for code {code} in sample {sample} made of pattern {pattern}")
                if code in sample:
                    fixed = sample[0:len(code)]
                    cost = len(pattern)
                    # print(f"pattern {pattern} is a match, cost is {cost}")
                    break
            # print(f"Reproduced code {code} with {fixed} at cost {cost}")
        elif '?' in jumble and len(jumble) == 1:
            fixed = 'r' * (len(code)+1)
            cost = 1     
        elif '?' in jumble and len(jumble) == 2:
            jumble.remove('?')
            fixed = jumble.pop() * (len(code)+1)
            cost = 1
            # print(f"Produced fixed code {fixed} at cost {cost}")
        else: # '?' in jumble with 2 or more letters
            # now it gets hard

            # one idea
            # strip leading and trailing ?
            # make a pattern of the rest
            # for each ? in the remaining pattern, try all letters, repeat the pattern, truncate, check if original snippet matches
            # if no match, try the next letter
            if code.startswith('?') or code.endswith('?'):
                print(f"trying code {code}")
                snippet = code.lstrip('?').rstrip('?')
                if '?' not in snippet:
                    sample = snippet * (len(code) // len(snippet) + 1)
                    # sample = sample[0:len(code)]
                    print(f"trying with trimmed snippet {snippet} for sample {sample}")
                    for i in range(len(snippet)):
                        if they_match(code, sample[i:]):
                            print(f"got a match for sample {sample} to {code} using snippet {snippet}. Cost is {len(snippet)}")
                            cost = len(snippet)
                            break

                    




            print(f"Unsolved {code}")
            

            

        # print(f"Produced fixed code {fixed} at cost {cost}")
        total += cost

    print(f"Final cost {total}")

def they_match(orig, sample):
    result = True
    for i,l in enumerate(orig):
        if l != '?':
            result = result and l == sample[i]

    return result

star1("4-test.input")
# star1("4.input")