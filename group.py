import os
import shutil
def view_folder():
   return [f for f in os.listdir() if not f.startswith('.')]
def change_dir(path):
    os.chdir(path)
def creation(extension,folder_name):
    all_files=view_folder()
    if any(file.lower().endswith(tuple(extension))for file in all_files):
        if not os.path.exists(folder_name):
            os.mkdir(folder_name)
            print(f'-**{folder_name} folder created 👍**-')
        else:
            print(f'-**{folder_name} folder already exists**-')
        for file in all_files:
            if file.lower().endswith(tuple(extension)) and os.path.isfile(file):
                shutil.move(file,os.path.join(folder_name,file))
                print(f'Moved {file}-->{folder_name}')

def sub_folder():
   while True:
       print('\n')
       print('--****Current Directory-',os.getcwd(),'****--\n')
       try:
           go_deep= int(input(f'1- Organize the Current Directory\n2- Go deep inside the Current Directory\n3- Go back(works when Child Directory is Current Directory)\n4- Go back to Base Directory\n5- Go back to Main Menu\n6- Exit\n Enter a NUMBER: '))
           print('\n')
           if go_deep==1:
               brain_sorting()
           elif go_deep==2:
               only_two()
           elif go_deep==3:
               go_back_var=go_back()
               os.chdir(go_back_var)
           elif go_deep==4:
               var=go_back_to_base_dir()
               os.chdir(var)
           elif go_deep==5:
               starting_point()
           elif go_deep==6:
               exit()
           else:
               print('❌,Enter a Valid number between 1-5')
       except ValueError:
           print('\n')
           print('❌,Please Enter a NUMBER')
def only_two():
     all_dir_as_list=[f for f in os.listdir() if not f.startswith('.')]
     print('----------Here are the Subdirectory----------')
     for i,file in enumerate(all_dir_as_list,start=1):
        print(f'{i}-{file}')
     print(f'{len(all_dir_as_list)+1}-Go Back 🔙')
     print(f'{len(all_dir_as_list)+2}-Go Back to base directory')
     print(f'{len(all_dir_as_list)+3}-Exit')
     new_location= path_modification(os.getcwd(),all_dir_as_list)
     change_dir(new_location)
     sub_folder()
def go_back():
     current_dir_equals_base_dir=['/storage/emulated/0/','/storage/emulated/0']
     current=os.getcwd()
     if current in current_dir_equals_base_dir:
          return os.getcwd()
     else:
          return os.path.dirname(os.getcwd())
def go_back_to_base_dir():
    return '/storage/emulated/0/'
def path_modification(location,list2):
  while  True:
    try:
       print('\n')
       value=int(input('Enter the Number to the Directory you want to Organize: '))
       if  value<=len(list2):
          return os.path.join(location,list2[value-1])
       elif value==len(list2)+1:
          return go_back()
       elif value==len(list2)+2:
          return go_back_to_base_dir()
       elif value==len(list2)+3:
          exit()
       else:
          print('\n')
          print(f'❌,Enter a number between 0-{len(list2)+3}')
    except ValueError:
         print('\n')
         print('❌Please,Enter a NUMBER')
def starting_point():
  while True:
    try:
        location=int(input("\n1- Enter 1 if Don't know the path of Target Directory\n2- Enter 2 if Know the path of Target Directory\n3- Exit\nEnter a  Number: "))
        if location==1:
             change_dir('/storage/emulated/0/')
             print('\n')
             print('NOTE:/storage/emulated/0/ is the base path')
             sub_folder()
        elif location==2:
              user_instruction()
        elif location==3:
              exit()
        else:
              print('\n')
              print('❌,Please Enter Above any NUMBER')
    except ValueError:
       print('\n')
       print('❌,Please Enter a NUMBER')
def brain_sorting():
   image_extension=['.jpg','.jpeg','.png','.gif','.bmp','.svg','heic','webp']
   video_extension=['.mp4','.mkv','.avi','.mov','.flv']
   docs_extension=['.pdf','.doc','.docx','.txt','.xls','.xlsx','.ppt','.pptx']
   music_extension=['.mp3','.wav','.aac','.flac']
   archive_extension=['.zip','.rar','.7z','.tar','.gz']
   program_extension=['.exe','.msi','.apk','.sh','.py','.js','.html','.md']

   creation(image_extension,'Image')
   creation(video_extension,'Videos')
   creation(docs_extension,'Docs')
   creation(music_extension,'Music')
   creation(archive_extension,'Archive')
   creation(program_extension,'Program')
   print('**********File Organized Successfully**********')
   exit()

def show_instructions():
    print("""
_________Instructions for Entering Directory Path___________

1. You can start from the base directory or skip it.
   - Base path is: /storage/emulated/0/
   - Both are valid:
      * /storage/emulated/0/Download/Telegram/
      * Download/Telegram/

2. Enter the directory name (case-sensitive).
   Example: Download , Music , Pictures
   Be careful → Downloads ≠ download ≠ Download

3. Go inside subdirectories one by one until you reach the folder you want to organize.
   Example: Download → Telegram → Docs

4. Always add '/' after each directory name.
   Correct: Download/Telegram/
   Wrong : Download/Telegram

5. Directory names are case-sensitive:
   If it shows DCIM, type DCIM/ (not dcim/ or Dcim/).

6. Final examples:
   ✅ Download/
   ✅ Download/Telegram/
   ✅ /storage/emulated/0/Download/Telegram/

7. If you type an invalid directory name,
   the program will show "Oops, invalid path" and ask again.

Don’t include spaces or wrong caps, otherwise program won’t find the folder.
-----------------------------end------------------------------
""")
    user_know_the_path()

def user_instruction():
     while True:
         try:
             print('\n')
             main= int(input('1- Instruction\n2- Knows the Instruction\n3- Main page\n4- Exit\nEnter a Number: '))
             if main==1:
                show_instructions()
             elif main==2:
                user_know_the_path()
             elif main==3:
                starting_point()
             elif main==4:
                 exit()
             else:
                print('\n❌,Enter a Number between 1-4')
         except ValueError:
                print('\n❌,Enter a Number')
def user_know_the_path():
     while True:
               base_path='/storage/emulated/0/'
               print('\n')
               path_to_organize=input('Enter the path or Enter 1 to go back: ')
               full_path=os.path.join(base_path,path_to_organize)
               if path_to_organize=='1':
                    user_instruction()
               else:
                    full_path=os.path.join(base_path,path_to_organize)
                    if path_to_organize.startswith('/storage/emulated/0'):
                        if os.path.isdir(path_to_organize):
                            change_dir(path_to_organize)
                            print(f'--Directory changed--:{os.getcwd()}')
                            brain_sorting()
                    else:
                         if os.path.isdir(full_path):
                             change_dir(full_path)
                             print(f'--Directory changed--:{os.getcwd()}')
                             brain_sorting()
                         else:
                             print('--****Oops,You have Enterd a invalid path****--')
print('\n')
print('--****Welcome to File Organizer****--')
starting_point()

