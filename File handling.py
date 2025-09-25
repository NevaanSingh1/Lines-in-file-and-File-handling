file = open("File handling.txt","r")
print("File is in read mode")
print (file.read())
file.close()

file_write = open("File handling.txt","a")
file_write.write("File is in write mode.....")
file_write.write("Hi I am penguin I am one year old")
file_write.close()
