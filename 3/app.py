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
                top = (i,j)
                try:
                    n=j
                    for k in range(i, len(grid[i])):
                        if(grid[i][n+1] == tree
                           and grid[k+1][j] == tree
                           and grid[k+1][n+1] == tree):
                            right = (i,n+1)
                            bottom = (k+1,j)
                            left = (k+1,n+1)
                            count+=1
                            print(f"Square Found")
                            print(f"{top}, {right}, {bottom}, {left}")
                            
                        n+=1
                except IndexError:
                    pass
                except Exception as e:
                    pass
    return count


def countRotated(grid):
    count = 0
    tree = "#"
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == tree:
                #found top corner
                top = (i,j)
                for m in range(i+1, len(grid)):
                    for n in range(j+1, len(grid[m])):
                        if grid[m][n] == tree:
                            #found right corner
                            right = (m,n)
                            x = m-i #4
                            y = n-j #2

                            bottomRow = right[0]+y
                            bottomColumn = right[1]-x
                            if bottomColumn < 0:
                                continue
                            bottom = (bottomRow,bottomColumn)

                            leftRow = bottom[0]-x
                            if leftRow < 0:
                                continue
                            leftColumn = bottom[1]-y
                            if leftColumn < 0:
                                continue
                            left = (leftRow,leftColumn)
                            
                            try:
                                if(grid[i][j] == tree and grid[m][n] == tree and grid[bottomRow][bottomColumn] == tree and grid[leftRow][leftColumn] == tree):
                                   print("Rotated square found")
                                   print(f"{top}, {right}, {bottom}, {left}")
                                   count+=1
                            except IndexError:
                                   pass
                            except Exception as e:
                                   pass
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
    print("=====")
    print(f"Squares: {count}")
    print("=====")
    count+=countRotated(grid)
    print(f"Plus rotated squares: {count}")


if __name__ == "__main__":
    main()
