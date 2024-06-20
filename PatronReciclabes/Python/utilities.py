import cv2
import numpy as np
import tkinter as Tk
from tkinter.filedialog import askopenfilename

import sys
sys.path.insert(0,'C:\\Users\\aritagamer\\Documents\\python_modules')

import try_python
import filtros_II as f2

def concat_img(*args) -> np.ndarray:

    val_y: int= 400 if (args[0].shape[0] > args[0].shape[1]) else 200
    val_x: int= val_y / ((float) (args[0].shape[0] / args[0].shape[1]))
    img_3o2: int= len( args[0].shape )

    show_img: np.ndarray = np.zeros((val_y,1),np.uint8) if (img_3o2 < 3) else np.zeros((val_y,1,3),np.uint8)
    for img in args:

        img = cv2.resize(img,None,fx = val_x/img.shape[1],fy = val_y/img.shape[0])
        show_img = np.concatenate((show_img,img),1)

    return show_img

def getROI(frameOR:np.ndarray)->np.ndarray:
    frame = frameOR[(frameOR.shape[0] - 300):,(frameOR.shape[1] - 200):,:] #getROI(frameOR,2,2,2)
        
    return cv2.cvtColor( frame , cv2.COLOR_BGR2GRAY).astype("uint8")
    #Filtros de imagen

def processImg(frameOR:np.ndarray)->np.ndarray:
    
    imgblur = cv2.medianBlur(frameOR.copy(),3)
    imgprom4 = cv2.inRange(imgblur.copy(),0,170)/255
    height = 100
    
    #Encontrar marcos
    return cv2.resize(imgprom4.copy().astype("uint8"),(int(height/2),height))