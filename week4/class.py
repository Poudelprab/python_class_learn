class Box:
    def __init__(self,length,width,height):
        self.length=length
        self.width=width
        self.height=height

    def calculate_area(self):
        return self.length*self.width*self.height

    def calculate_perimeter(self):
        return 4*(self.length+self.width+self.height)

    def print_dimensions(self):
        print(f"length: {self.length}, width: {self.width}, height: {self.height}")


#using the class
box=Box(5,3,2)
print(box.calculate_area())
print(box.calculate_perimeter())   
box.print_dimensions()