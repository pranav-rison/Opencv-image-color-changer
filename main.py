# python -m venv venv 
# venv\Scripts\activate
# pip install opencv-python

import os 
import cv2 

# print all images in folder not only images used in anuy forlder check file present in it 
# print(os.listdir("images")) 

# for i in os.listdir("images"):
#     print(i)   

# ip="images"  path in which images is present 
os.makedirs("bw_images",exist_ok=True)
op="bw_images"    # in which folder black and which images
for i in os.listdir("images"):
    img=cv2.imread(os.path.join("images",i))                     # Construct the full path to the image
    if img is None:                                             # Skip any files that are not valid images
        continue  
    gry=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    cv2.imwrite(os.path.join("bw_images",i),gry)                # Save the grayscale image in the "bw_images" folder with the same name

#! cv2.imread(filename, flags)
# flag is default in which colour you have to load the images  in above "images",i  is file name 
#! cv2.cvtColor(src, code)
#! cv2.imwrite(path, gry):
#? cv2.imwrite() is a function in OpenCV used to save an image to a file.
#? The os.path.join("bw_images", i) creates the full path to the file inside the bw_images folder (e.g., bw_images/image1.jpg).
#? cv2.imwrite() then takes that path and saves the grayscale image (gry) to that location.


