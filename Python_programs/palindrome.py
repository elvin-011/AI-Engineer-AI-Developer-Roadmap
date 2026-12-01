str=input("Enter the word to be checked:")
str_rev = str[::-1]                         #[::-1] enables to reverse the string in python
if str == str_rev:
    print("Entered string is palindrome.")
else:
    print("Entered string is not palindrome.")


