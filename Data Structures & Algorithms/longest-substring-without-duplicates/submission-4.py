class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxL = 0
        l = 0
        track = set()

        for r in range(len(s)):
            while s[r] in track:
                track.remove(s[l])
                l += 1
            track.add(s[r])
            maxL = max(maxL, r - l + 1)

        return maxL