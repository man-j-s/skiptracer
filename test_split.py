test_name = "John Smith"
test_name1 = "John Jordan Smith"
test_name2 = "Madonna"

name_split = test_name.split()
name_split1 = test_name1.split()
name_split2 = test_name2.split()

first = name_split[0]
if len(name_split) == 1:
    last = ""
else:
    last = name_split[-1]

print(first, last)

print(name_split)
print(name_split[0])
print(name_split[1])
print(name_split1[1])
print(name_split2[0])
print(name_split2[-1])
print(name_split2[1]) #trying edge case