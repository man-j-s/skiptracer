import dns.resolver

def has_mx_record(domain):
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return len(answers) > 0
    except Exception:
        return False

def check_email_mx(email):
    if "@" not in email:
        return False
    domain = email.split("@")[1]
    return has_mx_record(domain)


