class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> hash;

        for (int i = 0; i < nums.size(); i++) {
            // 1st Apporach is storing the value and index for future look up
            // int diff = target - nums[i];
            // if (hash.find(diff) != hash.end())
            //     return {hash[diff], i};
            // hash.insert({nums[i], i});

            // 2nd Apporach is storing diff value(aka wanted value) for the future look up
            if (hash.find(nums[i]) != hash.end())
                return {hash[nums[i]], i};
            int diff = target - nums[i];
            hash.insert({diff, i});
        }
        return {};
    }
};