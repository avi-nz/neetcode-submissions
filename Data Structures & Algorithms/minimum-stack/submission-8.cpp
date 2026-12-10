class MinStack {
private:
    std::stack<int> mainStack;
    std::stack<int> minStack;
    
public:
    MinStack() {

    }
    
    void push(int val) {
        mainStack.push(val);

        int minVal;

        if (!minStack.empty()) {
            minVal = min(val, minStack.top());
        }
        else {
            minVal = val;
        }
        minStack.push(minVal);
    }
    
    void pop() {
        mainStack.pop();
        minStack.pop();
    }
    
    int top() {
        return mainStack.top();
    }
    
    int getMin() {
        return minStack.top();
    }
};
