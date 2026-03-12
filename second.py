class car:
    def get_detail(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color
    
    def show_detail(self):
        print(self.brand, self.model, self.color)
c1 = car()
c2 = car()
c3 = car()

c1.get_detail("Toyota", "Corolla", "White")
c2.get_detail("Honda", "Civic", "Black")
c3.get_detail("Tesla", "Model3", "Red")

c1.show_detail()
c2.show_detail()
c3.show_detail()