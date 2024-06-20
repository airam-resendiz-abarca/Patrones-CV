import cv2
import numpy as np
import tkinter as Tk
from tkinter.filedialog import askopenfilename
from scipy.signal import correlate



def concat_img(*args) -> np.ndarray:

    val_y: int= 400 if (args[0].shape[0] > args[0].shape[1]) else 200
    val_x: int= val_y / ((float) (args[0].shape[0] / args[0].shape[1]))
    img_3o2: int= len( args[0].shape )

    show_img: np.ndarray = np.zeros((val_y,1),np.uint8) if (img_3o2 < 3) else np.zeros((val_y,1,3),np.uint8)
    for img in args:

        img = cv2.resize(img,None,fx = val_x/img.shape[1],fy = val_y/img.shape[0])
        show_img = np.concatenate((show_img,img),1)

    return show_img

def original(img) -> np.ndarray:
    
    return cv2.putText(img,"Original",(20,50),0,2,(255,255,255),10)

def afinamiento(img:np.ndarray, weight:int) -> np.ndarray:
    img_3o2: int= len( img.shape )

    arr: np.ndarray = np.zeros((3,3), np.float32)
    arr[1,1] = weight
    arr: np.ndarray = arr - ( np.ones((3,3),np.float32)/9)

    img_r:np.ndarray = None
    if(img_3o2 < 3):
    
        img_r = correlate(img,arr).astype("uint8")

    else:
        img_r = np.zeros((img.shape[0] + 2,img.shape[1] + 2 , img.shape[2])).astype("uint8")

        for i in range(img.shape[2] ):
            img_r[:,:,i] = correlate(img[:,:,i] ,arr).astype("uint8")
    convo = img_r.shape
    return img_r[1:convo[0]-1,1:convo[1]-1]
     

def impulso(img:np.ndarray,weight:int) -> np.ndarray:
    img_3o2: int= len( img.shape )

    arr: np.ndarray =  np.zeros((3,3),np.float32)
    arr[1,1] = weight
    img_r:np.ndarray = None
    if(img_3o2 < 3):
    
        img_r = correlate(img,arr).astype("uint8")

    else:
        img_r = np.zeros((img.shape[0] + 2,img.shape[1] + 2 , img.shape[2])).astype("uint8")

        for i in range(img.shape[2] ):
            img_r[:,:,i] = correlate(img[:,:,i] ,arr).astype("uint8")
    return img_r[1:img_r.shape[0]-1,1:img_r.shape[1]-1]

def corrimiento(img) -> np.ndarray:
    img_3o2: int= len( img.shape )
    arr: np.ndarray =  np.zeros((3,3),np.float32)
    
    arr[1,2] = 1
    img_r:np.ndarray = None
    if(img_3o2 < 3):
    
        img_r = correlate(img,arr).astype("uint8")

    else:
        img_r = np.zeros((img.shape[0] + 2,img.shape[1] + 2 , img.shape[2])).astype("uint8")

        for i in range(img.shape[2] ):
            img_r[:,:,i] = correlate(img[:,:,i] ,arr).astype("uint8")

    return img_r



if __name__ == "__main__":

    Tk.Tk().withdraw()
    filename = askopenfilename(title="Escoja una imagen")
    img = cv2.cvtColor( cv2.imread(filename) , cv2.COLOR_BGR2GRAY)

    cv2.imshow("Ejercicio B/N", concat_img(
        original(img.copy()),
        afinamiento(img.copy()),
        corrimiento(img.copy()),
        impulso(img.copy())
        ))
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    filename = askopenfilename(title="Escoja otra imagen")
    img_c = cv2.imread(filename)

    cv2.imshow("Ejercicio Color", concat_img(
        original(img_c.copy()),
        afinamiento(img_c.copy()),
        impulso(img_c.copy()),
        corrimiento(img_c.copy())
        ))
    cv2.waitKey(0)

    cv2.destroyAllWindows()
