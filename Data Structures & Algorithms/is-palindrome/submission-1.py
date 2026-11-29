class Solution:
    def isPalindrome(self, s: str) -> bool:
        forward = ""
        backward = ""

        for i in range(len(s)):
            if 'A' <= s[i] <= 'Z':
                forward+= s[i].lower()
            elif 'a' <= s[i] <= 'z':
                forward+=s[i]
            elif '0' <= s[i] <= '9':
                forward+=s[i]
        
        for i in range(len(s) - 1, -1, -1):
            if 'A' <= s[i] <= 'Z':
                backward+= s[i].lower()
            elif 'a' <= s[i] <= 'z':
                backward+=s[i]
            elif '0' <= s[i] <= '9':
                backward+=s[i]
        
        print(forward)
        print(backward)

        return forward == backward
        
                
        