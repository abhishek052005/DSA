class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        if rowIndex == 0:
            return [1]
        ans = [[1],[1,1]]
        if rowIndex == 1:
            return ans[-1]
        i = 3
        while i<rowIndex+2:
            p = ans[-1]
            temp = []
            temp.append(1)
            for j in range(i-2):
                c = p[j]+p[j+1]
                temp.append(c)
            temp.append(1)
            ans.append(temp)
            i+=1
        return ans[-1]