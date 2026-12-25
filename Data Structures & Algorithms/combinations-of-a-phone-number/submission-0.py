class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        self.result = []
        self.res = []

        mydict ={
            "2" : ["a" , "b" , "c"],
            "3" : ["d" ,  "e" , "f"],
            "4" : ["g" , "h" , "i"],
            "5" : ["j" , "k" , "l"],
            "6" : ["m" , "n" , "o"],
            "7" : ["p" , "q" , "r" , "s"],
            "8" : ["t" , "u" , "v"],
            "9" : ["w" , "x" ,"y" ,"z"]
        }
        
        n = len(digits)

        def dfs(res):

            if len(digits) == 0 :
                return []

            if len(res) == n:
                self.result.append("".join(res))
                return

            current_digit = digits[len(res)]
            for letter in mydict[current_digit]:
                self.res.append(letter)
                dfs(res)
                res.pop() 

        dfs(self.res)

        return  self.result               





        