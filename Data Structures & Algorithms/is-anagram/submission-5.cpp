class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size())
            return false; 
        std::unordered_map<char, int> hash_map;
        for (int i = 0; i < s.size(); i++) {
            hash_map[s[i]]++;
        }
        for (int i = 0; i < t.size(); i++) {
            hash_map[t[i]]--;
        }
        for (auto chr : hash_map) {
            if (chr.second != 0)
                return false;
        }
        return true;
    }
};
