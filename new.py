def is_palindrome(word):
    return word == word[::-1]

def find_palindromes_bruteforce(input_word):
    palindromes = []
    n = len(input_word)
    for i in range(n):
        for j in range(i + 1, n):
            if is_palindrome(input_word[i:j+1]):
                palindromes.append(input_word[i:j+1])
    return palindromes

string = "Hello! Did you see Anna? Wow!!"
palindromes = find_palindromes_bruteforce(string)
print ('Palindrome substrings of ',string,' are:\n',palindromes)