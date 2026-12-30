class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxL,l,r=1,0,1
        if(len(s)<1):
            return len(s)
        track={s[l]}
        count=0
        while r<len(s):
            while r<len(s) and s[r] not in track:
                track.add(s[r])
                r+=1
            maxL=max(maxL,r-l)
            while(r<len(s) and s[r] in track):
                track.remove(s[l])
                l+=1
        return maxL        




