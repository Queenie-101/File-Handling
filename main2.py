file=open("dummy.txt", "w")
#Write new data into the file
file.write("This is the new data written in the file.")
#Close the file
file.close()
#Reading the file to confirm if changed
file=open("dummy.txt", "r")
print(file.read())
file.close()