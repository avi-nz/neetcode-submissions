class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        int n = temperatures.size();
        std::vector<int> result(n, 0);
        std::stack<int> tempStack;
        int previousIndex;

        for (auto [index, temp] : std::views::enumerate(temperatures)) {
            while (!tempStack.empty() && temp > temperatures[tempStack.top()]) {
                previousIndex = tempStack.top();
                tempStack.pop();
                result[previousIndex] = index - previousIndex;
            }
            tempStack.push(index);
        }

        return result;
    }
};
