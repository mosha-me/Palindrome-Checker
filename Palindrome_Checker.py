# 🔄 Palindrome Checker

word = input("Enter a word: ")

reverse = word[::-1]

if word.lower() == reverse.lower():
    print(f"✅ '{word}' is a palindrome!")
else:
    print(f"❌ '{word}' is not a palindrome.")
