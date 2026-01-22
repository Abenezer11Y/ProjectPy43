class employee:
    def __init__(self):
        print("Employee created.")
    def __del__(self):
        print("Destuctor called.")
def create_Object():
    print("Making object...")
    obj = employee()
    print("Function end...")
    return obj
print("Calling create_Object() function...")
obj = create_Object()
print("Program ended...")