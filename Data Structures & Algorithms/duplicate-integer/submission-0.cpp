class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        int cnt=0;
        for(int i=0;i<nums.size();i++){
            for(int j=i+1;j<nums.size();j++){
                if(nums[i]==nums[j]) cnt++;
            }
        }
        if(cnt>=1) return true;
        else return false;
    }
};