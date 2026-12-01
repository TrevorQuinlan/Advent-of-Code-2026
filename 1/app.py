import sys


def loadExampleInput():
    exampleArray = []
    with open("example.txt", "r") as f:
        for line in f:
            exampleArray.append(line.strip())
    return exampleArray


def loadRealInput():
    realArray = []
    with open("input.txt", "r") as f:
        for line in f:
            realArray.append(line.strip())
    return realArray

def findMostCommonThree(array):
    nums = {}
    topThree = []
    for num in array:
        if num in nums:
            nums[num]+=1
        if num not in nums:
            nums[num] = 1
    sortedNums = dict(reversed(sorted(nums.items(), key=lambda item:item[1])))
    for key in sortedNums:
        topThree.append(key)
    return topThree[0:3]

def findLeastCommonThree(array):
    nums = {}
    leastThree = []
    for num in array:
        if num in nums:
            nums[num]+=1
        if num not in nums:
            nums[num] = 1
    sortedNums = dict(sorted(nums.items(), key=lambda item:item[1]))
    for key in sortedNums:
        leastThree.append(key)
    return leastThree[0:3]

def main():
    array = []
    if len(sys.argv) > 1:
        if sys.argv[1] == "example":
            array = loadExampleInput()
    else:
        array = loadRealInput()
    nums = findLeastCommonThree(array)
    total = 1
    for num in nums:
        total *= int(num)
    print(total)

if __name__ == "__main__":
    main()
