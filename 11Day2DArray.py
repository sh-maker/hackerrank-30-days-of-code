import math
import os
import random
import re
import sys



if __name__ == '__main__':

    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))

    maxNumber = -63 #-9*7 hourglass is of 7 number and -9 is minimum integer number user can input

    for i in range(4):
        for j in range(4):
            currentSum = (
                arr[i][j] + arr[i][j+1] + arr[i][j+2] + 
                arr[i+1][j+1] +
                arr[i+2][j] + arr[i+2][j+1] + arr[i+2][j+2]
            )
            maxNumber = currentSum if currentSum>maxNumber else maxNumber
    print(maxNumber)