x,y=~15,5
z=x + y
print(x,z)

# Output: -16 -11
# Explanation:
# The bitwise NOT operator (~) inverts the bits of the number.
# For 15 (which is 0000...1111 in binary), ~15 results in -16 (which is represented as 1111...0000 in two's complement).
# Therefore, z = -16 + 5 = -11.