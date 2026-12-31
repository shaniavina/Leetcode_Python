class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        if not s:
            return 0
        start = 0
        maxLength = 0
        lookup = {}
        for i in range(len(s)):
            if s[i] in lookup and start <= lookup[s[i]]: ## the last index position of the letter ('taamust')
                start = lookup[s[i]] + 1
            else:
                maxLength = max(maxLength, i - start + 1)
            lookup[s[i]] = i
        return maxLength




class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        ans = 0
        # charToNextIndex stores the index after current character
        charToNextIndex = {}

        i = 0
        # try to extend the range [i, j]
        for j in range(n):
            if s[j] in charToNextIndex:
                i = max(charToNextIndex[s[j]], i)

            ans = max(ans, j - i + 1)
            charToNextIndex[s[j]] = j + 1

        return ans


I use a variable-size sliding window and a hash map to track character frequencies. I expand the window by moving the right pointer. Whenever a duplicate appears, I shrink the window from the left until all characters are unique again. Then I update the maximum window length.”
Key insight
Why only check chars[r] > 1?

The previous window already contained unique characters. Therefore, only the newly added character can cause a duplicate.
Complexity
- Time — O(n). Each pointer moves forward at most n times, despite the nested while loop.
- Space — O(min(n, k)). Where k is the size of the character set.


    
