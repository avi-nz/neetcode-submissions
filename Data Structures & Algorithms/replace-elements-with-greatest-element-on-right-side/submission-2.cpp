class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        int largestNumber = arr.back();
        int currentNumber;

        for (int i = (arr.size() - 1); i > -1; i--) {
            currentNumber = arr[i];
            arr[i] = largestNumber;

            if (currentNumber > largestNumber) {
                largestNumber = currentNumber;
            }
        }

        arr.back() = -1;

        return arr;
    }
};