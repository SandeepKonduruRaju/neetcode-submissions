class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedword = ""
        for word in strs:
            encodedword += str(len(word))+ "#" + word
        #print(encodedword)
        return encodedword
    def decode(self, s: str) -> List[str]:
        i = 0
        res= []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            lenofwod = int(s[i:j])
            word = s[j+1:j+1+lenofwod]
            res.append(word)
            i = j+1+lenofwod
        return res
