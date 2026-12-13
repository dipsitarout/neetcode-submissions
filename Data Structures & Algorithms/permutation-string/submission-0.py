
class Solution:
    def isfreqsame(self, freq1, freq2):
        for i in range(26):
            if freq1[i] != freq2[i]:
                return False
        return True

    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = [0] * 26
        winfreq = [0] * 26

        for i in range(len(s1)):
            freq[ord(s1[i]) - ord('a')] += 1

        winsize = len(s1)

        for i in range(len(s2)):
            winfreq[ord(s2[i]) - ord('a')] += 1

            if i >= winsize:
                winfreq[ord(s2[i - winsize]) - ord('a')] -= 1

            if self.isfreqsame(freq, winfreq):
                return True

        return False
