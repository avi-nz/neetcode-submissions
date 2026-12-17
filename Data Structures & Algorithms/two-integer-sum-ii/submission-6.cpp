class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int leftPointer = 0;
        int rightPointer = numbers.size() - 1;
        int pointerSum;

        while (leftPointer < rightPointer) {
            pointerSum = numbers[leftPointer] + numbers[rightPointer];

            if (pointerSum > target) {
                rightPointer--;
            }
            else if (pointerSum < target) {
                leftPointer++;
            }
            else {
                return {leftPointer + 1, rightPointer + 1};
            }
        }
        return {};
    }
};
