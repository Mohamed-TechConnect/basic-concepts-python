class Laptop:
    def details(self, brand, model):
        return f"Laptop Brand: {brand}, Model: {model}"
    

lap1 = Laptop()
lap2 = Laptop()

print(lap1.details("Dell", "XPS 13"))

print(lap2.details("Apple", "MacBook Pro"))
