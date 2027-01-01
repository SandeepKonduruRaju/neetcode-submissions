class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dicts1 = defaultdict(int)
        dicts2 = defaultdict(int)
        if len(s2) < len(s1):
            return False
        for ch in s1:
            dicts1[ch] += 1
        print("dicts1:",dicts1)
        lens1 = len(s1)
        l = 0
        for r in range(lens1):
            dicts2[s2[r]] += 1
        print("before loop dicts2:",dicts2)
        if dicts1 == dicts2:
            return True
        for r in range(lens1,len(s2)):
            dicts2[s2[r]] += 1
            if r-l+1 > lens1:
                dicts2[s2[l]] -= 1
                if dicts2[s2[l]] == 0:
                    del dicts2[s2[l]]
                l += 1
            print("dicts2:",dicts2)
            if dicts1 == dicts2:
                return True
            
        return False
