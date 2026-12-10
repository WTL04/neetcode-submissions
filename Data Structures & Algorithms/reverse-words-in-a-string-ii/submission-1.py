class Solution:
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        s.reverse()

        start = 0
        for end in range(len(s)):
            
            # reach end of word, start two pointer string reversal
            if s[end] == " ":
                left = start
                right = end - 1

                while left < right:
                    
                    # swap
                    tmp = s[left]
                    s[left] = s[right]
                    s[right] = tmp

                    left += 1
                    right -= 1

                # set start as end
                start = end + 1

            # swap for the last word (does not have " ")
            if end + 1 == len(s):
                left = start
                right = end

                while left < right:
                    # swap
                    tmp = s[left]
                    s[left] = s[right]
                    s[right] = tmp

                    left += 1
                    right -= 1


# ["e","u","l","b"," ","s","i"," ","y","k","s"," ","e","h","t"]

"""
e:
    time: O(n)
    space: O(1)
"""
