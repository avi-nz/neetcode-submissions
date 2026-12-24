class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        std::stack<int> numStack;

        for (auto token : tokens) {
            if (token == "+" || token == "-" || token == "*" || token == "/") {
                int a = numStack.top();
                numStack.pop();

                int b = numStack.top();
                numStack.pop();

                int result;
                if (token == "+") result = a + b;
                else if (token == "-") result = b - a;
                else if (token == "*") result = a * b;
                else if (token == "/") result = b / a;

                numStack.push(result);
            }
            else numStack.push(stoi(token));
        }

        return numStack.top();
    }
};
