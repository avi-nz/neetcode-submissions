class Solution {
public:
    int maxArea(vector<int>& heights) {
        int rightPointer = heights.size() - 1;
        int leftPointer = 0;
        int maxVolume = 0;

        while (leftPointer < rightPointer) {
            int width = rightPointer - leftPointer;
            int height = min(heights[leftPointer], heights[rightPointer]);
            int volume = width * height;

            maxVolume = std::max(maxVolume, volume);

            if (heights[leftPointer] > heights[rightPointer]) {
                rightPointer--;
            }
            else {
                leftPointer++;
            }
        }

        return maxVolume;
    }
};
