class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        ar = [0] * 26
        for i in range(len(sentence)):
            ar[ord(sentence[i]) - 97] = 1
        for i in range(26):
            if ar[i] != 1:
                return False
        return True