import re

def check_password_strength(password):
    strength = 0
    feedback = []

    if len(password) >= 8:
        strength += 1
    else:
        feedback.append("❌ Password should be at least 8 characters long")

    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one lowercase letter")

    if re.search(r"[0-9]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1
    else:
        feedback.append("❌ Add at least one special character")

    if strength == 5:
        status = "Strong Password 💪"
    elif strength >= 3:
        status = "Medium Password 🙂"
    else:
        status = "Weak Password ⚠️"

    return status, feedback


password = input("Enter your password: ")
status, feedback = check_password_strength(password)

print("\nPassword Strength:", status)
if feedback:
    print("\nImprovements:")
    for msg in feedback:
        print(msg)
