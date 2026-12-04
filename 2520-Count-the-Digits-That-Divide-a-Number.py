class Solution:
    def countDigits(self, num: int) -> int:
        n=num
        count=0
        for x in str(num):
            if n % int(x) ==0:
                count+=1
        return count