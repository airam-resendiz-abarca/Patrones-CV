import numpy as np


class memoriaAB:
    def __init__(self):

        self.matrizMAX: np.ndarray = None
        self.matrizMIN: np.ndarray = None

    def Alpha(self,X:int, Y:int)->int:
        
        if(X == Y):
            return 1
        elif(X < Y):
            return 0
        else:
            return 2
        
    def Beta(self,X:int,Y:int)->int:
        sum:int = X+Y
        
        if(sum >= 2):
            return 1
        else:
            return 0

    def Add(self,Y:np.ndarray , X:np.ndarray):
        if(self.matrizMAX is None):
            self.matrizMAX:np.ndarray = np.zeros((X.shape[0],Y.shape[0])).astype("uint8")

        if(self.matrizMIN is None):
            self.matrizMIN:np.ndarray = np.ones((X.shape[0],Y.shape[0])).astype("uint8") * 2

        for i in range(X.shape[0]):
            for j in range(Y.shape[0]):
                
                alfa:int = self.Alpha(X[i] , Y[j])
                self.matrizMAX[i,j] = alfa if (  alfa > self.matrizMAX[i,j]) else self.matrizMAX[i,j]
                self.matrizMIN[i,j] = alfa if (  alfa < self.matrizMIN[i,j]) else self.matrizMIN[i,j]

    def recMax(self,X:np.ndarray)->np.ndarray:
        matrx = np.ones((self.matrizMAX.shape[0])) * 2

        for i in range(self.matrizMAX.shape[0]):
            for j in range(self.matrizMAX.shape[1]):
                beta:int = self.Beta(X[j],self.matrizMAX[i,j])
                matrx[i] = beta if (beta < matrx[i]) else matrx[i]
        return matrx.astype("uint8")
    
    def recMin(self,X:np.ndarray)->np.ndarray:
        matrx = np.zeros((self.matrizMAX.shape[0]))

        for i in range(self.matrizMIN.shape[0]):
            for j in range(self.matrizMIN.shape[1]):
                beta:int = self.Beta(X[j],self.matrizMIN[i,j])
                matrx[i] = beta if (beta > matrx[i]) else matrx[i]
        return matrx.astype("uint8")
    
    def __str__ (self):
        
        return self.matrizMAX.__str__() + "\n\n\n" + self.matrizMIN.__str__()
    
    def loadMem(self,mat:str ,max:bool = True):
        self.matrizMAX = np.loadtxt(mat+"MAX").astype("uint8")
        self.matrizMIN = np.loadtxt(mat+"MIN").astype("uint8")
        return
    
    def saveMem(self, mat:str):
        np.savetxt(mat + "MAX",self.matrizMAX)
        np.savetxt(mat + "MIN",self.matrizMIN)
        








if __name__ == "__main__":

    memoria = memoriaAB()

    X = np.array([1,0,1,0])
    Y = np.array([1,1,0])

    memoria.Add(X,Y)

    X = np.array([1,1,1,1])
    Y = np.array([0,0,1])

    memoria.Add(X,Y)

    X = np.array([0,0,1,1])
    Y = np.array([1,0,1])

    memoria.Add(X,Y)

    print(memoria.recMax(X))
    print(memoria.recMin(X))