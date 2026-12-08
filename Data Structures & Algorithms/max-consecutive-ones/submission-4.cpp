class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int currentStreak = 0;
        int longestStreak = 0;

        for (int num : nums) {
            if (num == 1) {
                currentStreak += 1;
                longestStreak = std::max(currentStreak, longestStreak);
            }
            else {
                currentStreak = 0;
            }
        }

        return longestStreak;
    }
};