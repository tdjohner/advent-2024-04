

# Teagan Johner
# advent of code 2024 12 4
# https://adventofcode.com/2024/day/4
# 
# Were going to iterate over the entire input looking for 'x'
# Wherever 'x' is found we grab all the relevant indecies, since there are only 8 possible
#  8   1   2
#   s..s..s
#   .a.a.a.
#   ..mmm..
# 7 samxmas 3
#   ..mmm..
#   .a.a.a.
#   s..s..s 
#  6   5   4


def xmas_search(filename):
    # Reading the input in by rows produces a 2D array.
    with open(filename, "r") as f:
        crossword = [list(line.strip()) for line in f]

    # declare margins of the grid, do not want to run off grid. Assumption: wrap-around words disallowed
    # luckily diagonal and straight margins must be the same:
    #
    # y
    # 0 xmas|
    # 1 x   |
    # 2  m  |
    # 3   a |
    # 4    s|
    # ------
    #  01234  x
    #
    # NOTICE x and y directions on the graph
    x_maximum = len(crossword[0]) - 4
    y_maximum = len(crossword) - 4
    x_minimum = y_minimum = 3

    result = 0
    mas = "MAS"

    for y, row in enumerate(crossword):
        for x, c in enumerate(row):
            if c == "X":
                if y >=  y_minimum:          
                    if mas == crossword[y-1][x] + crossword[y-2][x] + crossword[y-3][x]:            # case 1
                        result += 1
                    if x <= x_maximum:
                        if mas == crossword[y-1][x+1] + crossword[y-2][x+2] + crossword[y-3][x+3]:  # case 2 
                            result += 1
                if x <= x_maximum:
                    if mas == crossword[y][x+1] + crossword[y][x+2] + crossword[y][x+3]:            # case 3
                        result += 1
                    if y <= y_maximum:    
                        if mas == crossword[y+1][x+1] + crossword[y+2][x+2] + crossword[y+3][x+3]:  # case 4
                            result += 1
                if y <= y_maximum:
                    if mas == crossword[y+1][x] + crossword[y+2][x] + crossword[y+3][x]:            # case 5
                        result += 1
                    if x >= x_minimum:
                        if mas == crossword[y+1][x-1] + crossword[y+2][x-2] + crossword[y+3][x-3]:  # case 6
                            result += 1
                if x >= x_minimum:
                    if mas == crossword[y][x-1] + crossword[y][x-2] + crossword[y][x-3]:            # case 7
                        result += 1
                    if y >= y_minimum:
                        if mas == crossword[y-1][x-1] + crossword[y-2][x-2] + crossword[y-3][x-3]:  # case 8
                            result += 1
    return result


import sys

filename = sys.argv[1]
print(xmas_search(filename))