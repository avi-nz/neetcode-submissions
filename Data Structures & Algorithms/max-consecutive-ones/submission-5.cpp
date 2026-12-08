class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int currentStreak = 0;
        int longestStreak = 0;

        for (int num : nums) {
            if (num == 1) {
                currentStreak += 1;
                if (currentStreak > longestStreak) {
                    longestStreak = currentStreak;
                }
            }
            else {
                currentStreak = 0;
            }
        }

        return longestStreak;
    }
};