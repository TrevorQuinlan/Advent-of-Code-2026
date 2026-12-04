import sys


def fillGrid(file) -> []:
    grid = []
    i = 0
    with open(f"{file}.txt", "r") as f:
        for line in f:
            grid.append([])
            line = line.strip()
            for c in line:
                grid[i].append(c)
            i+=1
    return grid

def countSquares(grid):
    count = 0
    tree = "#"
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == tree:
                print(f"topleft tree: ({i},{j})")
                try:
                    n=j
                    for k in range(i, len(grid[i])):
                        if(grid[i][n+1] == tree
                           and grid[k+1][j] == tree
                           and grid[k+1][n+1] == tree):
                            count+=1
                            print(f"Square Found")
                        n+=1
                except IndexError:
                    print("Caught Index Error")
                except Exception as e:
                    print(f"Exception: {e}")
    return count


def main():
    arg = "input"
    if len(sys.argv) > 1:
        if sys.argv[1] == "example":
            arg = sys.argv[1]

    grid = fillGrid(arg)
    for line in grid:
        print(line)
    count = countSquares(grid)
    print(f"Squares: {count}")



if __name__ == "__main__":
    main()
