import shutil
import os

def move_bitch(source_directory, destination_dirctory):

    if os.path.isdir(destination_dirctory):
    
        shutil.rmtree(destination_dirctory)
        
    os.mkdir(destination_dirctory)

    all_shit = os.listdir(source_directory)
    
    for bitch in all_shit:
        bitch_path = os.path.join(source_directory, bitch)
        
        if os.path.isdir(bitch_path):
            new_destiny_path = os.path.join(destination_dirctory, bitch)
            move_bitch(bitch_path, new_destiny_path)
    
        else:
            shutil.copy(bitch_path, destination_dirctory)
