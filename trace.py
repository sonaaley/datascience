import numpy as np 
def create_matric(mc):
    print("\nARRAY"+str(mc)+"Elements:")
    array_1=map(int,input().split())  
    #print(arr)
    array_1 = np.array(list(array_1))
    print("\nARRAY"+str(mc)+",ROW COLUMN:")
    row, column = map(int, input().split())
    if(len(array_1) != (row * column)):
        print("The number of elements in the array does not match the specified row and column.")
        return create_matric(mc)
    array_1 = array_1.reshape(row, column)
    print("\nARRAY" + str(mc))
    print(array_1)
    print("\nTrace: ")
    return array_1
print(create_matric(1).trace())