class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest_streak = 0
        for num in numSet:
            if num - 1 not in numSet:
                current_num = num
                current_streak = 1

                while current_num + 1 in numSet:
                    current_num += 1
                    current_streak += 1
                
                longest_streak = max(longest_streak, current_streak)
        return longest_streak
        
        
        
        
        
        
        
        
        
        
        
        numSet = set(nums)
        maxLength = 0
        while len(numSet) > 0:
            seed = None
            for n in numSet:
                seed = n
                if seed is not None:
                    break
            numSet.remove(seed)
            lowerBound = seed
            upperBound = seed
            
            while lowerBound - 1 in numSet:
                lowerBound -= 1
                numSet.remove(lowerBound)
            while upperBound + 1 in numSet:
                upperBound += 1
                numSet.remove(upperBound)
            maxLength = max(maxLength, upperBound - lowerBound + 1)
        return maxLength
            
                


A straightforward approach would be to sort the array and then traverse it to find the longest consecutive sequence. However, sorting takes O(n log n) time, and we want to achieve linear time.

To optimize this, I can use a hash set, which allows me to perform membership checks in O(1) time on average and automatically eliminates duplicates.

The key observation is that I only need to start counting from the beginning of each consecutive sequence.

For any number num, if num - 1 exists in the set, then num must be part of a sequence that starts somewhere earlier, so I can skip it.

Otherwise, I've found the beginning of a new sequence. I keep checking whether the next consecutive number exists, incrementing the current streak until the sequence ends.

Finally, I update the longest streak I've found so far and return it.

Although there is a nested while loop, the overall expected time complexity is O(n). This is because we only start traversing a sequence from its smallest element. Each distinct number belongs to exactly one consecutive sequence, so it can only be visited once during sequence expansion.

Therefore, the total work performed by all inner loops combined is linear. Assuming constant-time hash set operations on average, the overall time complexity is O(n).

The auxiliary space complexity is O(n) because the hash set stores up to n distinct elements. All other variables require constant space.
