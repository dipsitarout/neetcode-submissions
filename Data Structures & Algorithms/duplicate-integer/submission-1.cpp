class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int>st;
        for(int x=0;x<nums.size();x++){
            if(st.find(nums[x])!=st.end()){
                return true;
            }
            st.insert(nums[x]);

        }
        return false;
        
    }
};