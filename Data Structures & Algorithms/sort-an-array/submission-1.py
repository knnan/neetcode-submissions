class Solution:

    def merge(self,arr,l,m,r):
            left = arr[l:m+1]
            right = arr[m+1:r+1]
            i = 0
            j = 0
            k = l
            
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    arr[k] = left[i]
                    i+= 1
                    k += 1
                else:
                    arr[k] = right[j]
                    j+= 1
                    k+=1
            while i < len(left):
                arr[k] = left[i]
                i+= 1
                k+=1
            while j < len(right):
                arr[k] = right[j]
                j+=1
                k+=1

    def merge_sort(self,nums,left,right):
        if left >= right:
            return
        
        mid = (left+right)//2
        self.merge_sort(nums,left,mid)
        self.merge_sort(nums,mid+1,right)
        self.merge(nums,left,mid,right)
        



    def sortArray(self, nums: List[int]) -> List[int]:
            self.merge_sort(nums,0,len(nums)-1)
            return nums



        


        