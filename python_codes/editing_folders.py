import os

os.chdir('C:/Users/leekh/Downloads/')# the creating folder will all exist in this filepath

print("----------------------To create folder-------------------")
os.makedirs('link-3') #makedir is best 
os.mkdir('link-3') 

print("-------------------To delect the folders--------------------------")
os.removedirs('link-3')
os.rmdir('link-3') #but hear rmdir() is best because we can delect specific fle not all existing one

print("----------------------To rename the files in folder----------------------")
os.rename('old_name_file.txt','new_name_file.txt')







print(os.listdir()) #It will print the last result & it will print the file names in the folder
