from backend.services.email_guess import email_guess

print(email_guess("John", "Smith", "CBCLtd"))
print(email_guess("John","","CBCLtd"))
print(email_guess("John","", "CBCLtd"))
print(email_guess("J","Smith","CBCLtd"))