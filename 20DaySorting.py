#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    # Write your code here
    swapped = False
    numberofswaps= 0
    for _ in range(n):
        for i in range(n-1):
            if a[i]>a[i+1]:
                a[i],a[i+1] = a[i+1],a[i]
                numberofswaps+=1
                swapped = True

        if not swapped:
            break
        
    print(f"Array is sorted in {numberofswaps} swaps.")
    print(f"First Element: {a[0]}")
    print(f"Last Element: {a[-1]}")