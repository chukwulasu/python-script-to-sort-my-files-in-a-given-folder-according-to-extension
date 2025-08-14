import os
import shutil

print("This is a simple script to sort files in a folder according to file extnesions\n\n")
pathVariable = input("Enter the path that has the files you want to sort: ")
if os.path.exists(pathVariable):
    folderPath = input('enter the folder you want to keep the folders for sorting: ')
    if os.path.exists(folderPath):
        fileExtensions = input('what are the file extensions you want to sort, please enter in lower case and separate each with a comma: ')
        listOfFileExtensions = (fileExtensions.replace(',',' ')).split()# list of file extensions entered by user
        
        for extension in listOfFileExtensions:
            for file in os.listdir(pathVariable):
                if os.path.isfile(os.path.join(pathVariable,file)):
                    if os.path.join(pathVariable,file).lower().endswith(extension):
                        extensionFolderName = (f'{extension.upper()} files')
                        extensionFolderPath = os.path.join(folderPath,extensionFolderName)# contains path to the folder current file is being sorted into
                        os.makedirs(extensionFolderPath, exist_ok=True)
                        shutil.move(os.path.join(pathVariable,file),extensionFolderPath)
    else:
        print(f'{folderPath} doesn\'t exist')
else:
    print(f'{pathVariable} doesn\'t exist')