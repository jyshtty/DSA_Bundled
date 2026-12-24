class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        last_seen = {}
        l = 0
        max_len = 0

        for r in range(len(s)):

            if s[r] in last_seen:
                if l <= last_seen[s[r]]:
                    l = last_seen[s[r]] + 1
            
            max_len = max(max_len, r-l+1)
            last_seen[s[r]] = r
        
        return max_len

if __name__ == "__main__":
    sol = Solution()
    print(sol.lengthOfLongestSubstring("abcabcbb"))