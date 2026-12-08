class Converters: 
    def __init__(self, value): 
        self.value = value
        
    
    
    def converter_to_binary(self, number): 
        if number == 0: 
            return 0 
        else: 
            return number % 2 + 10 * self.converter_to_binary(number // 2)


if __name__ == "__main__":
    c = Converters(10)
    print(c.converter_to_binary(10))  # Output: 1010
    print(c.converter_to_binary(120209290)) # Output: 111001000110011101010010
