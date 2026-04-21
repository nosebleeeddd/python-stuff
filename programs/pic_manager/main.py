# Script that will cleaning up
# directories for picture file.
# REMOVES DUPLICATES, SEPERATE FOLDERS BY MONTHS and ROOT FOLDER IS YEAR

import os
import shutil
import re
import platform
import datetime

# destinations
source = "/home/wicca/Wicca/programming/pythonGit/file_manager/test_files"
target = "/home/wicca/Wicca/programming/pythonGit/file_manager/test_output"

# extension filter
EXTS = ["jpg", "png", "jpeg", "mov", "mp4"]

# regex for matching a date pattern, -? makes hyphen optional
DATE_PATTERN = '.*(20\d\d)-?([01]\d)-?([0123]\d).*'

# list of all files in directory
files = os.listdir(source)

# Match the month number with name and set month folder
def getFolder(year, monthNumber):
    if(monthNumber == "01"):
        monthFolder = "01 January"
    elif(monthNumber == "02"):
        monthFolder = "02 February"
    elif(monthNumber == "03"):
        monthFolder = "03 March"
    elif(monthNumber == "04"):
        monthFolder = "04 April"
    elif(monthNumber == "05"):
        monthFolder = "05 May"
    elif(monthNumber == "06"):
        monthFolder = "0 June"
    elif(monthNumber == "07"):
        monthFolder = "07 July"
    elif(monthNumber == "08"):
        monthFolder = "08 August"
    elif(monthNumber == "09"):
        monthFolder = "09 September"
    elif(monthNumber == "10"):
        monthFolder = "10 October"
    elif(monthNumber == "11"):
        monthFolder = "11 November"
    elif(monthNumber == "12"):
        monthFolder = "12 December"

    return year + "/" + monthFolder



# IF DATE IS NOT IN FILE NAME, we find the date created
def creation_date(path_to_file):
    # Try to get the data a file was created, falling back to
    # last modified if that isnt't possible
    if platform.system() == 'Windows':
       timestamp = os.path.getctime(path_to_file)
    else:
        stat = os.stat(path_to_file)
        try:
            timestamp = stat.st_birthtime
        except AttributeError:
            # We're probably on linux. As an easy way
            # we just use last modified
            timestamp = stat.st_mtime
    return datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

# get date from FILENAME
def get_date(folder, file):
    match_obj = re.match(DATE_PATTERN, file)
    if(match_obj):

        # .group extracts the regex matching text, grouped by regex order
        year = match_obj.group(1)
        month = match_obj.group(2)
    else:

        # call our creation_date method
        date_created = creation_date(folder + "/" + file)
        match_obj = re.match(DATE_PATTERN, date_created)
        if(match_obj):
            year = match_obj.group(1)
            month = match_obj.group(2)
        else:
            print("Unable to get date" + file)


    return {"year": year, "month": month}



# if ETX filters match, get the date of file from source
for file in files:
    if(file.lower().endswith(tuple(EXTS))):
        date = get_date(source, file)
        year = date["year"]
        month = date["month"]

        if(year == "0" or month == "0"):
           continue;

        folder = getFolder(year, month)

        target_folder = target + "/" + folder

        # creates folder if it doesnt exist
        if(not os.path.exists(target_folder)):
           os.makedirs(target_folder)

        # move the files to folder
        source_file = source + "/" + file
        target_file = target_folder + "/" + file
        if(not os.path.exists(target_file)):
            shutil.move(source_file, target_file)

        # IF FILE EXISTS ALREADY AND EXACTLY SAME SIZE DELETE IT
        else:
           if os.stat(source_file).st_size == os.stat(target_file).st_size:
                print("Duplicate file, deleting" + file)
                os.remove(source_file)
           else:
                # might want to rename and move
                print("Duplicate file, different size" + file)







