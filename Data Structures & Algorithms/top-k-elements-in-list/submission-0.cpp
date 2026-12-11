class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq;
        unordered_map<int, int> mp;
        for(int x:nums){
            mp[x]++;
        }
        for(auto it:mp){
            pq.push({it.second,it.first});//freq then val
        

            if(pq.size()>k){
                pq.pop();
            }
        }
        vector<int>ans;
        while(!pq.empty()) {
            ans.push_back(pq.top().second);//freq,el hai pq mei so return el here
            pq.pop();
        }

        return ans;
    }
};
