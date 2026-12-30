class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        
        if numRows == 1:
            return [[1]]
        ans = [[1],[1,1]]
        if numRows == 2:
            return ans
        i = 3
        while i<numRows+1:
            p = ans[-1]
            temp = []
            temp.append(1)
            for j in range(i-2):
                c = p[j]+p[j+1]
                temp.append(c)
            temp.append(1)
            ans.append(temp)
            i+=1
        return ans

        