class Solution {
public:
    int maxArea(vector<int>& heights) {
        int left = 0;
        int right = heights.size() - 1;
        int max_water_volume = 0;
        int width;
        int height;
        int water_volume;

        while (left < right) {
            width = right - left;
            height = std::min(heights[left], heights[right]);
            water_volume = width * height;

            max_water_volume = std::max(max_water_volume, water_volume);

            if (heights[left] < heights[right]) {
                left += 1;
            }
            else {
                right -= 1;
            }
        }

        return max_water_volume;
    }
};
