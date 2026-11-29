class Solution:
    def longestPalindrome(self, s: str) -> str:
        # count = 0
        longest = 0
        longest_sub = ""


        for i in range(len(s)):
            

            for left, right in [(i,i), (i,i+1)]:
                count = 0
                while(left >= 0 and right < len(s)):
                    if s[left] == s[right]:
                        count+=right - left + 1
                        if count >= longest:
                            longest_sub = s[left:right+1]
                            longest = count
                        left-=1
                        right+=1

                    
                    else:
                        break
        
        return longest_sub
            
        