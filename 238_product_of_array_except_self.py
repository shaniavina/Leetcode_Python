class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1 for i in range(len(nums))]
        right = [1 for i in range(len(nums))]
        res = [1 for i in range(len(nums))]

        for i in range(1, len(nums)):
            left[i] = nums[i - 1] * left[i - 1]
        
        for i in reversed(range(len(nums) - 1)):
            right[i] = nums[i + 1] * right[i + 1]

        for i in range(len(nums)):
            res[i] = left[i] * right[i]
        return res
        
        
        
        
        length = len(nums)
        res = [1] * length

        for i in range(1, length):
            res[i] = nums[i - 1] * res[i - 1]
        
        right = 1
        for i in reversed(range(length)):
            res[i] = res[i] * right
            right *= nums[i]
            
        return res


The key observation is that the product of all elements except the current element can be decomposed into two parts — the product of all elements to its left and the product of all elements to its right.

So I can precompute two auxiliary arrays, left and right, where left[i] represents the product of all elements strictly before index i, and right[i] represents the product of all elements strictly after index i.

I initialize both arrays with ones because one is the multiplicative identity.

Then I make a forward pass to compute the prefix products and a backward pass to compute the suffix products.

Finally, I multiply the two arrays element-wise to obtain the result.

Let \(n\) be the length of the input array.

The time complexity is O(n) because I make three linear passes through the array. Since these passes are sequential, their complexities are additive.

The auxiliary space complexity is O(n) because I maintain two additional arrays of size \(n\), excluding the output array.



  Yes. I notice that I don't actually need to store both the prefix and suffix arrays.

First, I can reuse the output array to store the prefix products.

Then, as I traverse the input array from right to left, I only need to keep track of the running suffix product, which can be maintained using a single variable.

At each index, I multiply the existing prefix product by the running suffix product to obtain the final result. After that, I update the running suffix product by multiplying it by the current element.

This allows me to eliminate both auxiliary arrays while maintaining the same linear time complexity.


The time complexity remains O(n) because I make two linear passes through the input array.

The auxiliary space complexity is reduced to O(1) because, aside from the output array, I only maintain a constant number of variables.
