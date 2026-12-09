class Solution {
public:
    int calPoints(vector<string>& operations) {

        std::vector<int> result;
        int sum = 0;
        
        for (string operation : operations) {

            if (operation == "+") {
                result.push_back(result[result.size() - 1] + result[result.size() - 2]);
            }
            else if (operation == "D") {
                result.push_back(result[result.size() - 1] * 2);
            }
            else if (operation == "C") {
                result.pop_back();
            }
            else {
                result.push_back(stoi(operation));
            }
        }

        for (int score : result) {
            sum += score;
        }

        return sum;
    }
};