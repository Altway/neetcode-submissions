class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        response = 1
        if len(s) == 1:
            return response
        i = 0
        j = 1
        n = len(s)
        sub_string = set(s[i])
        while i<n:        
            while j<n:
                pre_len = len(sub_string)
                sub_string.add(s[j])
                post_len = len(sub_string)
                if pre_len == post_len:
                    break
                j += 1
            response = max(response, post_len)
            sub_string.remove(s[i])
            i += 1
        return response