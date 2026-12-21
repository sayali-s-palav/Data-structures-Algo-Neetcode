"""
Given a string s, return true if it is a palindrome, otherwise return false.

A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.

Note: Alphanumeric characters consist of letters (A-Z, a-z) and numbers (0-9).

Example 1:

Input: s = "Was it a car or a cat I saw?"

Output: true

"""

def valid_palindrome(string: str) -> bool:
    left, right = 0, len(string) - 1

    while left < right :
        while left < right and not valid_alphaNum(string[left]) :     # We will ignore the non-alphanumeric chars and move to the next elem
            left += 1
        while left < right and not valid_alphaNum(string[right]) :    # We also didnt use the library function instead created custom func
            right -= 1

        if string[left].lower() != string[right].lower() :
            return False
        left += 1
        right -= 1
        
    return True

def valid_alphaNum(char): 
    return (ord("A") <= ord(char) <= ord("Z") or
            ord("a") <= ord(char) <= ord("z") or
            ord("0") <= ord(char) <= ord("9")
            )

def valid_palindrome1(string: str) -> bool:
    clean_string = "".join(char.lower() for char in string if char.isalnum())   # We removed the spaces and special symbols earlier 
    print(clean_string)
    left = 0
    right = len(clean_string) - 1

    while left <= right :
        if clean_string[left] != clean_string[right]:
            print(f"The char that didnt match is : left : {clean_string[left]} and right : {clean_string[right]} ")
            return False
        left += 1
        right -= 1
    return True


def isPalindrome(s: str) -> bool:
    newStr = ""                 # takes additional memory for this new string

    for c in s:
        if c.isalnum():
            newStr += c.lower()
    print(newStr)
    return newStr == newStr[::-1]       # [::-1] is the easiest way to reverse string



if __name__ == "__main__": 
    print(valid_palindrome("Was it a car or a cat I saw?"))
    # print(isPalindrome("Was it a car or a cat I saw?"))