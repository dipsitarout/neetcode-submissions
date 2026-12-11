class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size()){
            return false;
        }
        unordered_map<char,int>mp;
        unordered_map<char,int>mq;

        for(char i :s){
            mp[i]++;
        }
        for(char i :t){
            mq[i]++;
        }
        if(mp==mq) return true;
        return false;



    }
};
