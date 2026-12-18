class Solution:
    def reverse(self, x: int) -> int:
            INT_MAX = 2**31 - 1  # 2147483647
    
            sign = -1 if x < 0 else 1
            x = abs(x)
            rev = 0

            while x > 0:
                digit = x % 10
                x //= 10

                # Check for 32-bit overflow BEFORE updating rev
                if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                    return 0

                rev = rev * 10 + digit

            return sign * rev