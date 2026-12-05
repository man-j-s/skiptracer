from backend.services.scoring import score_result

linkedin = {"title": "John Smith - Manager at City of Toronto", "snippet": "Toronto, Ontario, Experience: City of Toronto."}
obituary = {"title": "John SMITH Obituary - Toronto, ON", "snippet": "John Smith passed away peacefully in Toronto."}
baseball = {"title": "Josh Smith Stats, Age, Position", "snippet": "Toronto Blue Jays baseman."}
directory = {"title": "180 results for John Smith in Toronto ON", "snippet": ""}
portfolio = {"title": "John Smith Portfolio", "Experience": "IT Developer"}

print(score_result(linkedin, "John Smith", "Toronto", "City of Toronto", "linkedin"))
print(score_result(obituary, "John Smith", "Toronto", "City of Toronto", "web"))
print(score_result(baseball, "John Smith", "Toronto", "City of Toronto", "web"))
print(score_result(directory, "John Smith", "Toronto", "City of Toronto", "directory"))
print(score_result(portfolio, "John Smith", "Toronto", "City of Toronto", "portfolio"))