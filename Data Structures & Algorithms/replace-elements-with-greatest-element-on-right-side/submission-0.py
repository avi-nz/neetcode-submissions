class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        largest_number = arr[-1]

        for i in range(len(arr) - 1, -1, -1):
            current_number = arr[i]
            arr[i] = largest_number

            if current_number > largest_number:
                largest_number = current_number
        
        arr[-1] = -1

        return arr
            