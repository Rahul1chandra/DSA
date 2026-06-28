#https://chatgpt.com/s/t_6a414161d22081918c956adfe282fb09


class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        result = 1

        if n < 0:
            x = 1 / x
            n = -n

        while n > 0:
            if n%2 == 1:
                result = result * x

            x = x*x # 2, 4, 16, 32 
            n = n//2 

        return result
