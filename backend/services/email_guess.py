def email_guess(first_name, last_name, domain):
    # guess = f"{first_name}.{last_name}@{domain}".lower() #fString
    guess = {"email":f"{first_name}.{last_name}@{domain}".lower(),"confidence":0.5,"note":""}
    first_name_only = {"email":f"{first_name}@{domain}".lower(),"confidence":1, "note":""}
    initial_last = {"email":f"{first_name[0]}{last_name}@{domain}".lower(),"confidence":1, "note":""}
    return [guess,first_name_only,initial_last]
    first_name = "John"
    last_name = "Smith"
    domain = f"{first_name}, {last_name}"
    return domain + "@" + employer_name