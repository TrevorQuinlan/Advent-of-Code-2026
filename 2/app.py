import sys

pattern = "roygbv"

def getTargets(arg=None):
    targets = ""
    if arg == "example":
        with open("example.txt", "r") as f:
            line = f.readline()
            targets+=line.strip()
    else:
        with open("input.txt", "r") as f:
            line = f.readline()
            targets+=line.strip()
    return targets

def countSteps(targets, pattern) -> int:
    count = 1
    index = 1
    for target in targets:
        while(target != pattern[index]):
            print(f"INDEX {index}")
            print(f"TARGET {target} != {pattern[index]}")
            print(f"Count {count}")
            print()
            index = (index+1)%len(pattern)
            count+=1
        count+=1
        index = (index+1)%len(pattern)

    return count
        
def rearrange(targets):
    newTargets = ""
    r = 0
    o = 0
    y = 0
    g = 0
    b = 0
    v = 0
    for target in targets:
        match target:
            case "r":
                r+=1
            case "o":
                o+=1
            case "y":
                y+=1
            case "g":
                g+=1
            case "b":
                b+=1
            case "v":
                v+=1
    newTargets+=("r"*r)
    newTargets+=("v"*v)
    newTargets+=("b"*b)
    newTargets+=("g"*g)
    newTargets+=("y"*y)
    newTargets+=("o"*o)
    return newTargets


def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "example":
            array = getTargets("example")
    else:
        array = getTargets("input.txt")
    count = countSteps(array, pattern)
    print("Original input")
    print(count)
    print()
    newTargets = rearrange(array)
    count = countSteps(newTargets, pattern)
    print("Rearranged input")
    print(count)


if __name__ == "__main__":
    main()

