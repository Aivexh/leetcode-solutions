
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();

        vector<int> left(n, 1), right(n, 1);

        // Step 1: Calculate non-decreasing lengths from left
        for (int i = 1; i < n; i++) {
            if (nums[i] >= nums[i - 1]) {
                left[i] = left[i - 1] + 1;
            }
        }

        // Step 2: Calculate non-decreasing lengths from right
        for (int i = n - 2; i >= 0; i--) {
            if (nums[i] <= nums[i + 1]) {
                right[i] = right[i + 1] + 1;
            }
        }

        // Step 3: Find the answer without replacement
        int ans = 1;

        for (int i = 0; i < n; i++) {
            ans = max(ans, left[i]);
        }

        // Step 4: Try replacing each element
        for (int i = 0; i < n; i++) {

            int l = (i > 0) ? left[i - 1] : 0;
            int r = (i < n - 1) ? right[i + 1] : 0;

            // If both sides exist, check if they can be connected
            if (l > 0 && r > 0) {
                if (nums[i - 1] <= nums[i + 1]) {
                    ans = max(ans, l + 1 + r);
                }
                else {
                    ans = max(ans, max(l + 1, r + 1));
                }
            }
            else {
                ans = max(ans, l + r + 1);
            }
        }

        return ans;
    }
};
