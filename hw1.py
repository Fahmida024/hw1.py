class Phone:
    def __init__(self, c, b, m,z):
        self.color=c
        self.brand=b
        self.model=m
        self.size=z
    def display(self):
        print('color:' + self.color)
        print('brand:'+ self.brand)
        print('model:'+ self.model)
        print("size:"+ self.size)
    def update(self):
        size=input('What is the new size')
        self.size=size

car1=Phone('Blue','Samsung','A51','big')
car1.display()
car1.update()