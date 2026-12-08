class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        int largest_number = arr.back();
        int current_number;

        for (int i = (arr.size() - 1); i > -1; i--) {
            current_number = arr[i];
            arr[i] = largest_number;

            if (current_number > largest_number) {
                largest_number = current_number;
            }
        }

        arr.back() = -1;

        return arr;
    }
};