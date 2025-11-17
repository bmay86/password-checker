# Ask the user for a username and store it in the 'username' variable
username = input('what is your username? ')

# Ask the user for a password and store it in the 'password' variable
password = input('what is your password? ')

# Calculate how long the password is
password_length = len(password)

# Replace password characters with * symbols for display purposes
hidden_password = '*' * password_length

# Show the user a message that doesn't reveal their actual password
print(f'{username}, your password {hidden_password}, is {password_length} characters long')

