
#Mine project: strings

filename = " project report .txt  "

#clean filename
name , extension= filename.split(".")
filename = ".".join((name.rstrip() , extension)) 

#check logging correctly 
print(filename)

cleaned = filename.strip().lower().replace(" ","_")

#display the file 
print("Original file:", filename)
print("cleaned file:", cleaned)

if cleaned.endswith(".txt"):
    print("This is a file, ready for automation")