
class Solution {
public:
    bool isPalindrome(string s) {
        string t;

        for (int i = 0; i < s.length(); i++) {
            if (isalnum(s[i])) {
                t += tolower(s[i]);
            }
        }

        string rev;

        for (int i = t.length() - 1; i >= 0; i--) {
            rev += t[i];
        }

        return t == rev;
    }
};
