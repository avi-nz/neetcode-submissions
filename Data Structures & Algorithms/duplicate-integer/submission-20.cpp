class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        std::unordered_set<int> hasAppeared;

        for (int num : nums) {
            if (hasAppeared.contains(num)) {
                return true;
            }
            else {
                hasAppeared.insert(num);
            }
        }

        return false;
    }
};