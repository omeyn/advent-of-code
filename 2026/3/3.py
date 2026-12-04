import os

os.chdir('2026/3')

def star1(input_file):
    f = open(input_file, "r")
    tree_map = []
    for i, line in enumerate(f):
        tree_map.append(line.strip())

    max_size = len(tree_map[0])

    total_count = 0
    for row in range(max_size-1):
        # print(f"Looking for squares with top left in row {row}")
        total_count += squares_in_row(row, tree_map)
        total_count += rotated_squares_in_row(row, tree_map)

    # draw_map(tree_map)
    print(f"star 2 total squares: {total_count}")


def squares_in_row(row, tree_map):
    # start at i,j, move right from i until hit
    # if hit, count the size, then check i+size,j, and i,j+size. if all hits, that's a square
    # increment i by size, start again
    count = 0
    offset = 0
    for col in range(len(tree_map)):
        if tree_map[row][col] == '#':
            # print(f"found a # at {row},{col} and checking for a square")
            for y in range(col+1, len(tree_map[row])):
                # print(f"checking {row},{y} which is {tree_map[row][y]}")
                if tree_map[row][y] == '#':
                    # print(f"found a # at {row},{y} which is top right of square for top left of {row},{col}")
                    offset = y-col
                    if row+offset < len(tree_map[row]) and col+offset < len(tree_map[row]) and tree_map[row+offset][y] == '#' and tree_map[row+offset][col] == '#':
                        # print(f"found a # at {row+offset},{y} which is bottom left of square")
                        # print(f"found a # at {row+offset},{col} which is bottom right of square")
                        count += 1
                        # print(f"Got square, incrementing count to {count}")
                    # else:
                        # print("no matching bottom half of square")

    return count


def rotated_squares_in_row(row, tree_map):
    # start from the highest point in the rotated square
    # given row 'row', and go through all cols 'col'
    # calculate all straight lines headed SE from our point. Don't check further east than we have west available, nor south given available north
    # for every point on all lines, check for a # 
    # if hit, record offset
    # calculate bottom corner points given offset, and check those points

    count = 0
    for col in range(len(tree_map)):
        if tree_map[row][col] == '#':
            print(f"found # at {row},{col}, possible top left of square")
            top_rights = find_possible_top_right(row, col, tree_map)
            for i,j in top_rights:
                if tree_map[i][j] == '#':
                    print(f"got # as possible top right {i},{j}")
                    diff_i = i-row
                    diff_j = j-col
                    # check bottom right
                    # tl 0,4
                    # tr 4,6 diff from tl 4,2 (diff_i, diff_j)
                    # br 6,2 diff from tr 2,-4 (diff_j, -diff_i)
                    # bl 2,0 diff from br -4, -2 (-diff_i, -diff_j)
                    br_i = i + diff_j
                    br_j = j - diff_i
                    # check bottom left
                    bl_i = br_i - diff_i
                    bl_j = br_j - diff_j
                    if safe_coord(br_i, tree_map) and safe_coord(br_j, tree_map) and safe_coord(bl_i, tree_map) and safe_coord(bl_j, tree_map) and tree_map[br_i][br_j] == '#' and tree_map[bl_i][bl_j] == '#':
                        # print("found square")
                        count += 1

            
    return count

def safe_coord(i, treemap):
    return i >= 0 and i < len(treemap)

def find_possible_top_right(row, col, tree_map):
    # list of tuples giving point and its offset
    top_rights = []
    for i in range(row+1, len(tree_map)):
        for j in range(col+1, len(tree_map)):
            if tree_map[i][j] == '#':
                # print(f"Found possible top right at {i},{j}")
                top_rights.append((i,j))

    return top_rights

def draw_map(tree_map):
    for line in tree_map:
        print(line)


# star1("3-test.input")
star1("3.input")

# star2("3.input")