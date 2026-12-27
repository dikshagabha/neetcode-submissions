class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        rows = len(words)
        
        
        for i in range(rows):
            for j in range(len(words[i])):
                if j>=rows or i >= len(words[j]):
                    return False
                    
                if words[i][j]!=words[j][i]:
                    return False
                
            
        return True