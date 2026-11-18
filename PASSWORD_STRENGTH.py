
import re

print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter your password: ")

score = 0
feedback = []

# Check password length
if len(password) >= 8:
    score += 1
else:
    feedback.append("Use at least 8 characters.")

# Check uppercase letters
if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("Add at least one uppercase letter.")

# Check lowercase letters
if re.search(r"[a-z]", password):
    score += 1
else:
    feedback.append("Add at least one lowercase letter.")

# Check numbers
if re.search(r"[0-9]", password):
    score += 1
else:
    feedback.append("Add at least one number.")

# Check special characters
if re.search(r"[^A-Za-z0-9]", password):
    score += 1
else:
    feedback.append("Add at least one special character.")

# Classify password strength
print("\nPassword Strength:")

if score <= 2:
    print("WEAK PASSWORD")
elif score <= 4:
    print("MEDIUM PASSWORD")
else:
    print("STRONG PASSWORD")

# Display feedback
if feedback:
    print("\nSuggestions to improve your password:")
    for suggestion in feedback:
        print("-", suggestion)
else:
    print("Your password meets all the basic requirements!")
