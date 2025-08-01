
class MyClass:
    def __init__(self):
        print("Hello World!")
        self.kk = "123"
                
    def mymethod(self):
        print("Hello World" + self.kk)
        if self.kk == "12":
            print("Hello World" + self.kk)            
        else:
            print("haha" + self.kk)

        return 0	#MyClass.mymethod()
    
    def __del__(self):
        print("Bye World")
        return 0	#MyClass.__del__()

def main():
    a = MyClass()
    a.mymethod()
    del a
    return 0	#main()


if __name__ == "__main__":	
    main() #main()

