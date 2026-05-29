
I created a File Organizer Tool using Python.
It automatically sorts files into folders based on their file type.
Example : Images go to “Images” folder , Videos go to “Videos” folder , Documents go to “Documents” folder
It is useful for desktops, laptops, and bulk file handling.
It helps users manage messy folders in a single click.
I used Python with modules: os, shutil, collections.
Defined a dictionary for file categories and extensions.
Used os.listdir() to read files from folder.
Created folders automatically using os.makedirs().
Moved files using shutil.move().
Counted files category-wise using defaultdict.
