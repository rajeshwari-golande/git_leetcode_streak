// Pattern: CHANGE_ME
// Difficulty: Hard
// Problem: 127. Word Ladder
// Link: https://leetcode.com/problems/word-ladder

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        #BFS
        if endWord not in wordList:
            return 0
        s=set(wordList)
        q=deque([(beginWord,1)]) #word,no of words in the seq
        visited=set()
        visited.add(beginWord)
        while q:
            word,steps=q.popleft()
            if word==endWord:
                return steps
            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    new_word=word[:i]+ch+word[i+1:]
                    if new_word in s and new_word not in visited:
                        visited.add(new_word)
                        q.append((new_word,steps+1))
        return 0

# Time Complexity: O(N × 26 × L²) = O(N × L²)

# Space Complexity: O(N × L)

# N = Number of words in wordList

# L = Length of each word

# 26 = Number of possible lowercase English letters