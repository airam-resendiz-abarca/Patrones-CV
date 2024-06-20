import cv2
import os

import filtros as flt

comandos = {
    "sat":1,
    "lum":1
    }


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
    


if __name__ == "__main__":
    dir_path: str = os.path.dirname(os.path.realpath(__file__)) #Obtiene la direccion del archivo actual

    img_path: str = f"{dir_path}\camera.jpg"
    camera = cv2.VideoCapture(0) #Inicia la camara
    inp: str = ""

    while(inp != "n"):
        
        ret, arr = camera.read() #Lee la camara
        arr = cv2.flip(arr,1)
        arr_BN = cv2.cvtColor(arr,cv2.COLOR_BGR2GRAY) #Conversion a escala de grises
        arr_BN = flt.afinamiento(arr_BN,comandos["sat"]) #Efecto de afinamiento a la imagen

        cv2.imwrite(img_path,arr_BN) #Guarda la imagen en un archivo
        print(img_path)#Envia la direccion y nombre del archivo al proceso principal
        
        inp = list_Command(input()) #Obtiene la entrada del proceso principal para permitirle tomar otra captura
        
            
        