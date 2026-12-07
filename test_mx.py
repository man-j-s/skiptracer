from backend.services.email_check import has_mx_record

print(has_mx_record("jeemail.com"))
print(has_mx_record("thisdomaindoesnotexist.com"))
print("john.smith@gmail.com".split("@"))
print("john.smith@gmail.com".split("@")[0])
print("john.smith@gmail.com".split("@")[1])
print("notanemail".split("@")[1])