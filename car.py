class Car:
    def __init__(self,make,model,year):
        self.make=make
        self.mode=model
        self.year=year
    def EngineStarts(self):
        print(f"{self.mode} engine starts drrrrrnnn.......")
alto=Car('honda','honda',1999)
bmw=Car('honda','honda',1999)
print(alto.make,alto.mode,alto.year)
print(bmw.make,bmw.mode,bmw.year)
print(alto.EngineStarts())