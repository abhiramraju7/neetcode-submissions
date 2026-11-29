class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # if(len(s) <1):
        #     return 0


        start = 0
        end = start

        longest = 0
        sub_set = set()

        while end < len(s):
            if s[end] in sub_set:
                # sub_set = set()
                sub_set.remove(s[start])
                start+=1

                
            else:
                sub_set.add(s[end])
                end+=1
                longest = max(len(sub_set), longest)

        
        return longest
            
        
                
        