import cv2
import os

import memoriaAB
import numpy as np
import utilities
import sys
import threading

comandos = {
    "minV":0,
    "maxV":170
    }

recMax = None
recMin = None
orig = (0,30)


def list_Command(command:str) -> str:
    ''' Funcio que se encarga de procesar la entrada del proceso principal y dividirla en comandos 
        esta funcion retorna el primer valor que es el caracter de control
        
        Funciones permitidas:
        -> #sat valor
    '''
    lista = command.split("#")
    if(len(lista) > 1):
        for i in lista[1:]:
            s_command,value = i.split()
            comandos[s_command] = int( value )
    return lista[0]

def getSum(arra:np.ndarray)->int:
    count = 0
    for i in arra:
        count += 1 if (i != 0) else 0
    return count

def threadFunMax(array:np.ndarray):
    global recMax

    recMax = modelo.recMax(array)

def threadFunMin(array:np.ndarray):
    global recMin

    recMin = modelo.recMin(array)

    


if __name__ == "__main__":
    dir_path: str = os.path.dirname(os.path.realpath(__file__)) #Obtiene la direccion del archivo actual

    img_path: str = f"{dir_path}\camera.jpg"
    camera = cv2.VideoCapture(0) #Inicia la camara
    modelo:memoriaAB.memoriaAB = memoriaAB.memoriaAB()
    modelo.loadMem(f"{dir_path}\Bruno")

    lastText = ""
    inp: str = ""

    while(inp != "n"):
        
        #Lectura de la camara
        ret,frameOR = camera.read()
        frameOR = cv2.flip(frameOR,1)
        img = utilities.getROI(frameOR.copy())
        imgprom2 = utilities.processImg(
            img.copy(),
            minV=comandos["minV"],
            maxV=comandos["maxV"])

        trecMax = threading.Thread(target=threadFunMax,args=(imgprom2.copy().flatten(),))
        trecMax.start()

        trecMin = threading.Thread(target=threadFunMin,args=(imgprom2.copy().flatten(),))
        trecMin.start()

        imgshow = utilities.concat_img(
            img,
            imgprom2*255
        )
        
        trecMax.join()
        trecMin.join()
        if(getSum(recMax) == 1):
            if(recMax[0] == 1):
                lastText = "carton"
            elif(recMax[1] == 1):
                lastText = "botella"
            elif(recMax[2] == 1):
                lastText = "lata"
        elif(getSum(recMin) == 1):
            if(recMin[0] == 1):
                lastText = "carton"
            elif(recMin[1] == 1):
                lastText = "botella"
            elif(recMin[2] == 1):
                lastText = "lata"
        
        
        cv2.putText(imgshow,lastText,orig,2,1,(128),2,cv2.LINE_AA)
        cv2.imwrite(img_path,imgshow) #Guarda la imagen en un archivo
        print(f"{img_path} #{recMax} #{recMin}")#Envia la direccion y nombre del archivo al proceso principal
        
        inp = list_Command(input()) #Obtiene la entrada del proceso principal para permitirle tomar otra captura
        
            
        