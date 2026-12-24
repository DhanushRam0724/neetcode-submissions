class Solution:
    def longestPalindrome(self, s: str) -> str:
        st_idx = 0
        ans = 1
        for i in range(len(s)):

            #odd length palindrome
            left = right = i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > ans:
                    ans = right - left + 1
                    st_idx = left

                left -= 1
                right += 1

            #even length palindrome

            left = i
            right = i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > ans:
                    ans = right - left + 1
                    st_idx = left

                left -= 1
                right += 1

        return s[st_idx: st_idx + ans]