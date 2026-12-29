class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        dic = {}
        for word in strs:
            key = ''.join(sorted(word))
            if key in dic:
                dic.get(key).append(word)
            else:
                dic[key] = [word]
        return dic.values()


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        aDic = defaultdict(list)
        for s in strs:
            aDic[''.join(sorted(s))].append(s)
        return [aDic[k] for k in aDic]
        

My approach is to use a hash map to group anagrams together.

The key observation is that two strings are anagrams if and only if they have the same sorted representation.

For example, “eat,” “tea,” and “ate” all become “aet” after sorting.

So I iterate through the input array, sort each string, and use the sorted string as the key in my hash map. The corresponding value is a list of original strings that share the same key.

I'm using defaultdict(list) so that I don't need to explicitly check whether a key already exists.

Finally, I return all the values in the hash map.

Time complexity — O(N × K log K)
For each of the N strings, sorting takes O(K log K) time. Joining and hashing take linear time in K. Since sorting is the dominant operation, the overall expected time complexity is O(N K log K).

Space complexity — O(N × K)
In the worst case, every string has a unique sorted representation, so we need to store N keys, each of length up to K. We also store N references to the original strings. Therefore, the overall space complexity is O(N K).



This is where you can impress the interviewer.
Yes. Assuming the input contains only lowercase English letters, we can avoid sorting by using a character frequency array of size 26 as our signature.

Since two strings are anagrams if and only if their character frequencies are identical, we can convert the frequency array into a tuple and use it as the dictionary key.

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord('a')] += 1

            groups[tuple(count)].append(s)

        return list(groups.values())
