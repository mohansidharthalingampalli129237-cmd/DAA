class Solution:
    def validSequence(self, word1, word2):

        # last[j] = position of word2[j]
        # when matching word2 from right to left
        last = [-1] * len(word2)

        i = len(word1) - 1
        j = len(word2) - 1

        while i >= 0 and j >= 0:
            if word1[i] == word2[j]:
                last[j] = i
                j -= 1
            i -= 1

        answer = []

        # We are allowed to change only one character
        canChange = True

        j = 0

        for i in range(len(word1)):

            if j == len(word2):
                break

            # Case 1: characters are equal
            if word1[i] == word2[j]:
                answer.append(i)
                j += 1

            # Case 2: characters are different
            # Use our one allowed change only if
            # the remaining characters can still match
            elif canChange and (
                j == len(word2) - 1
                or i < last[j + 1]
            ):
                answer.append(i)
                j += 1
                canChange = False

        if j == len(word2):
            return answer

        return []