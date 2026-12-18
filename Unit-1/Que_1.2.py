print("\n===== TEXT FORENSICS & PASSWORD AUDITOR =====")

# User Input
text = input("Enter a paragraph: ")
password = input("Enter your password: ")

# Word and Sentence Count
words = text.split()

sentences = text.count(".") + text.count("!") + text.count("?")

print("\n===== TEXT ANALYSIS REPORT =====")

print("Total Words:", len(words))
print("Total Sentences:", sentences)
print("Total Characters:", len(text))

# Character Breakdown
upper = 0
lower = 0
digits = 0
special = 0
spaces = 0

for ch in text:

    if ch.isupper():
        upper += 1

    elif ch.islower():
        lower += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome Words
print("\n===== PALINDROME WORDS =====")

palindrome_words = []

for word in words:

    clean_word = word.strip(".,!?;:()[]{}\"'").lower()

    if len(clean_word) > 1:
        if clean_word == clean_word[::-1]:
            palindrome_words.append(clean_word)

print(palindrome_words)

# Reversed Words
print("\n===== REVERSED WORDS =====")

for word in words:
    print(word[::-1], end=" ")

print()

# Masked Preview
print("\n===== MASKED PREVIEW =====")

masked = text[:3] + "*" * max(0, len(text) - 6) + text[-3:]

print("Original:", text)
print("Masked:", masked)

# Password Security Check
print("\n===== PASSWORD SECURITY REPORT =====")

score = 0

# Rule 1: Minimum 10 Characters
if len(password) >= 10:
    print("Length: PASSED")
    score += 1
else:
    print("Length: FAILED")

# Rule 2: Uppercase and Lowercase
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("Mixed Case: PASSED")
    score += 1
else:
    print("Mixed Case: FAILED")

# Rule 3: At Least One Digit
if any(ch.isdigit() for ch in password):
    print("Digit: PASSED")
    score += 1
else:
    print("Digit: FAILED")

# Rule 4: Special Symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("Special Symbol: PASSED")
    score += 1
else:
    print("Special Symbol: FAILED")

# Rule 5: No Spaces
if not any(ch.isspace() for ch in password):
    print("No Spaces: PASSED")
    score += 1
else:
    print("No Spaces: FAILED")

# Final Result
print("\n===== FINAL RESULT =====")

print("Password Score:", score, "/5")

if score == 5:
    print("Password Strength: VERY STRONG")

elif score >= 3:
    print("Password Strength: MEDIUM")

else:
    print("Password Strength: WEAK")

print("\nProgram Completed!")