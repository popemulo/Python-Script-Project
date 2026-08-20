import sys
import pathlib
import os
from PIL import Image, ImageFilter

#Grab the first and second argument



#Check if the new folder exists if not create it
image_folder = sys.argv[1]
output_folder = sys.argv[2]

#print(image_folder,output_folder)

#Check if the output folder exists

if not os.path.exists(output_folder):
    os.makedirs(output_folder)


# Loop through the image_folder get the images and save them in the output folder

for filename in os.listdir(image_folder):
    img = Image.open(f'{image_folder}{filename}')
    clean_name = os.path.splitext(filename)[0]
    img.save(f'{output_folder}{clean_name}.png','png')
    print(f"Done with converting image {clean_name} to png!")

#Loop through Pokedex
#Convert images to png
#Save them to the new folder




