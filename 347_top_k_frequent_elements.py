class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_dict = {}
        for num in nums:
            if num in num_dict:
                num_dict[num] += 1
            else:
                num_dict[num] = 1
        

        
        # num_pairs = [(count, num) for num, count in num_dict.items()]
        # num_pairs.sort(reverse=True)

        # return [num for count, num in num_pairs[:k]]

        heap = []
        for num, count in num_dict.items():
            if len(heap) < k:
                heapq.heappush(heap, (count, num))
            else:
                heapq.heappushpop(heap, (count, num))

        return [num for count, num in heap]



I would approach this problem in two steps.

First, I iterate through the input array and use a hash map to count the frequency of each element.

Then, one straightforward approach would be to sort all the unique elements by frequency in descending order and return the first k elements.

However, since we only care about the top k most frequent elements, we can avoid sorting the entire collection by maintaining a min-heap of size k.

I store each element as a tuple of its frequency and its value, so the least frequent element in the heap is always at the root.

While the heap contains fewer than k elements, I simply push new elements into it. Once the heap is full, I use heappushpop to insert the new element and discard the smallest one.

This ensures that at any point, the heap contains the top k most frequent elements we've seen so far, or all of them if fewer than k have been processed.

Finally, I extract the values from the heap and return them, since the problem allows the result to be in any order.


Time complexity — O(N + M log K)
Building the frequency map takes O(N) time on average. Then we iterate through M distinct elements, and each heap operation takes at most O(log K) time because the heap size is bounded by K. Therefore, the overall expected time complexity is O(N + M log K).

Since M ≤ N, we can also express the upper bound as O(N log K) for K ≥ 2. When K = 1, it is O(N).
Space complexity — O(M + K) = O(M)
The frequency map requires O(M) space, and the heap requires O(K) space. Since K is at most M, the overall auxiliary space complexity is O(M), which is O(N) in the worst case.
