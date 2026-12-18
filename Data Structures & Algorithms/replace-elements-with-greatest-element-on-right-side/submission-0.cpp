class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        int maxVal = -1;
        
        for (int i = arr.size() - 1; i >= 0; i--) {
            if (arr[i] > maxVal) {
                int temp = arr[i];
                arr[i] = maxVal;
                maxVal = temp;
            } else {
                arr[i] = maxVal;
            }
        }
        return arr;
    }
};