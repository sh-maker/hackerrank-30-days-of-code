# import math

# def is_prime(n):
#     if n <= 1:
#         return False
#     if n <= 3:
#         return True
#     if n % 2 == 0 or n % 3 == 0:
#         return False

#     limit = int(math.sqrt(n)) + 1
#     for i in range(5, limit, 6):
#         if n % i == 0 or n % (i + 2) == 0:
#             return False
#     return True

# T = int(input())
# for _ in range(T):
#     n = int(input())
#     if is_prime(n):
#         print("Prime")
#     else:
#         print("Not prime")
