class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in range(len(strs)):
            count = len(strs[i])
            res += str(count) + "#" + strs[i]
        return res

    def decode(self, s: str) -> List[str]:
        res1 = []  # List to hold the decoded words
        i = 0  # Pointer marking the start of each length number

        while i < len(s):  # Keep going until we've read the entire string 's'
            j = i  # Start a second pointer at 'i' to hunt for '#'
            while s[j] != "#":  # Slide 'j' forward until the character at index j is '#'
                j += 1

            length = int(s[i:j])  # Convert the digits between i and j into an integer
            start = j + 1  # First character of the word (right after '#')
            end = start + length  # Index where the word ends (exclusive)
            word = s[start:end]  # Slice out the exact word of size 'length'

            res1.append(word)  # Save the decoded word to our result list
            i = end  # Jump 'i' to the start of the next encoded chunk

        return res1  # Return the complete list of decoded words
