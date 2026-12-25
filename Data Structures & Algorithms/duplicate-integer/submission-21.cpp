class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        std::unordered_set<int> result;

        for (auto num : nums) {
            if (result.contains(num)) {
                return true;
            }
            else result.insert(num);
        }

        return false;
    }
};