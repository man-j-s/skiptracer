from backend.services.classify import classify_url

print(classify_url("https://ca.linkedin.com/in/john-smith-1634823a"))
print(classify_url("https://www.facebook.com/p/John-Smith-123/"))
print(classify_url("https://www.canada411.ca/search/si/1/John+Smith/Toronto+ON/"))
print(classify_url("https://www.netflix.com/title/123"))
print(classify_url("https://en.wikipedia.org/wiki/John_Smith"))