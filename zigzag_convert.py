"""LeetCode 6: Zigzag Conversion.

1. String is written in a zigzag pattern 
2. Code reading the string and converting to a new string via
counting number of rows

 """

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        result = [''] * numRows
        index, step = 0, 1

        for char in s:
            result[index] += char
            if index == 0:
                step = 1
            elif index == numRows - 1:
                step = -1
            index += step

        return ''.join(result)