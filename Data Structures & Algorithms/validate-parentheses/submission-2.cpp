class Solution {
public:
    bool isValid(string s) {
        std::stack<char> myStack;
        std::unordered_map<char, char> pairMap = {{')', '('},{']', '['},{'}', '{'}};

        for (char c : s) {
            if (pairMap.contains(c)) {
                if (!myStack.empty() && myStack.top() == pairMap[c]) {
                    myStack.pop();
                }
                else {
                    return false;
                }
            }
            else {
                myStack.push(c);
            }
        }
        return myStack.empty();

    }
};
