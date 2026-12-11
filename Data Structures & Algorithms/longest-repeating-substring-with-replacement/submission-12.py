class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        response = 1
        if n == 1:
            return response
        i = 0
        j = 1
        max_letter = s[0]
        char_dict = defaultdict(int)
        char_dict[s[0]] += 1
        char_dict[s[1]] += 1
        while i<=j<n:
            if char_dict[s[i]] > char_dict[max_letter]:
                max_letter = s[i]    
            if char_dict[s[j]] > char_dict[max_letter]:
                max_letter = s[j]        
            #print((i,j, max_letter, char_dict, response))    
            if (j-i+1) - char_dict[max_letter] <= k:
                response = max(response, (j-i+1))
                if j == n-1:
                    return response
                j += 1       
                char_dict[s[j]] += 1
            else:
                if j-i == 1:
                    if j == n-1:
                        return response
                    j += 1
                    char_dict[s[j]] += 1                                   
                char_dict[s[i]] -= 1
                i += 1
          
        return response