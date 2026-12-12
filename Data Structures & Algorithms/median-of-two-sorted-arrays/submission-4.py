class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        def brute_force():
            arr = nums1 + nums2
            arr.sort()
            n = len(arr)

            # is even
            if n % 2:
                m = (n//2)
                return (arr[m-1]+arr[m])/2
            else:
                m = (n//2)
                return arr[m]

        def two_pointers():
            n1 = len(nums1)
            n2 = len(nums2)
            median = (n1+n2) // 2
            isEven = True if ((n1+n2) % 2) == 0 else False

            i = j = 0
            k = -1

            def res(prev,cur):
                
                if isEven:
                    return (prev+cur)/2
                else:
                    return cur

            prev = cur = 0
            while i < n1 and j < n2:
                prev = cur

                if nums1[i] <= nums2[j]:

                    cur = nums1[i]

                    i += 1
                else:
                    cur = nums2[j]
                    j += 1
                k += 1

                if k == median:
                    return res(prev,cur)
            


                
            while i < n1:
                prev = cur
                cur = nums1[i]
                i+= 1
                k += 1
                if k== median:
                    return res(prev,cur)

            while j < n2:
                prev = cur
                cur = nums2[j]
                j += 1
                k += 1
                if k == median:
                    return res(prev,cur)
        return two_pointers()

