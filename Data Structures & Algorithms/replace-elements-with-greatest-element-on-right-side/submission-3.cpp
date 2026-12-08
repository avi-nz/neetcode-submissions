class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        int rightMax = -1;
        int currentNumber;

        for (int i = (arr.size() - 1); i > -1; i--) {
            currentNumber = arr[i];
            arr[i] = rightMax;
            rightMax = std::max(currentNumber, rightMax);
        }

        return arr;
    }
};