'''name= "Tony Stark"
print(name.replace("Tony Stark", "Achal Shende"))
print(name.replace(" ", "Achal"))'''

'''name = "Tony Stark Iron"
print(name.replace(" ", "Achal"))
print(name.replace("  ", "Achal"))
print(name.replace("", "Achal"))
print(name.split(","))
print(name.split())'''

#indexing in string
name = "CSe2026125"
print(name[0])
print(name[-2])
print(name[0:3]) #0 index and 3 is size
print(name[3:7])
print(name[-7:7])

name = " CSe2026125 "
print(name.strip())  #extra space remove
name = " CSe 2026 125 "
print(name.strip()) 
print(name.replace(" ", ""))
name = " cese 2026 125 "
print(name.upper())
print(name.title())  #1st capital upper
