class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length=len(nums)
        left=[1]*length
        right=[1]*length
        product=[]
        for l in range(1,length):
            left[l]=left[l-1]*nums[l-1]

        for r in range(length-2,-1,-1) :
            right[r]=right[r+1]*nums[r+1]
        
        for i in range(0,length):
            product.append(left[i]*right[i])
        
        return product

        
