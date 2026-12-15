def email_guess(first_name, last_name, domain):
    # guess = f"{first_name}.{last_name}@{domain}".lower() #fString
    guess = {"email":f"{first_name}.{last_name}@{domain}".lower(),"confidence":0.5,"note":""}
    first_name_only = {"email":f"{first_name}@{domain}".lower(),"confidence":1, "note":""}
    second_name_only = f"{first_name[0]}{last_name}@{domain}".lower()
    return [guess,first_name_only,second_name_only]
    first_name = "John"
    last_name = "Smith"
    domain = f"{first_name}, {last_name}"
    return domain + "@" + employer_name