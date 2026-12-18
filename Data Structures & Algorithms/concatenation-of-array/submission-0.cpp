class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        vector<int> vct(2 * nums.size());
        for (int i = 0; i < nums.size(); i++)
        {
            vct[i] = nums[i];
            vct[nums.size() + i] = nums[i];
        }
        return vct;
    }
};