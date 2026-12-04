password = input("Enter password: ")

length = len(password)
first_char = password[0]
last_char = password[-1]
reversed_pw = password[::-1]

print("Length:", length)
print("First character:", first_char)
print("Last character:", last_char)
print("Reversed:", reversed_pw)

digits = 0
upper = 0
lower = 0
special = 0

for ch in password:
    if ch.isdigit():
        digits = digits + 1
    elif ch.isupper():
        upper = upper + 1
    elif ch.islower():
        lower = lower + 1
    else:
        special = special + 1

print("Digits:", digits)
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Special characters:", special)

has_letter = (upper + lower) >= 1

if length >= 8 and digits >= 1 and upper >= 1 and lower >= 1 and special >= 1:
    strength = "Strong"
elif length >= 6 and digits >= 1 and has_letter:
    strength = "Medium"
else:
    strength = "Weak"

print("Strength:", strength)

if length > 4:
    masked = password[:2] + ("*" * (length - 4)) + password[-2:]
else:
    masked = password

print("Masked:", masked)
