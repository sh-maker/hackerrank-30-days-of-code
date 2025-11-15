def longestConsecutive(n):
    return max(len(gro) for gro in bin(n)[2:].split('0'))

if __name__ == '__main__':
    n = int(input().strip())
    print(longestConsecutive(n))
