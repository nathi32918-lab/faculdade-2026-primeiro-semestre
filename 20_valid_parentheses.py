class Solution:
    mapping:dict = dict({'{': '}', '[': ']', '(': ')'})
    enclosing: list[int] = []
    def isValid(self, s: str) -> bool:
        total = len(s)
                
        if total % 2 != 0:
            print('length is odd')
            return False
        
        index = 0
        while index < total - 1:
            if index in self.enclosing:
                continue

            key = s[index]
            ahead = index + 1

            print('key:', key)
            print('index:', index)
            print('ahead:', ahead)

            while ahead < total:      
                complement = s[ahead]                          
                print('complement:', complement)
                if self.mapping[key] == complement:
                    self.enclosing.append(ahead)
                    break                
                ahead += 2
            # return False            
                
        return True
        

s = Solution()
print('Result:', s.isValid('{}')) # True
# print('Result:', s.isValid('()[]{}')) # True 
# print('Result:', s.isValid('(]')) # False