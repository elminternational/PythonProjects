
file = open("myfile.txt", "r") #r = read, w=write, a=append
content = file.read()
file.close()
print(content)


with open("myfile.txt", "a") as file:
    file.write("\nbread")




