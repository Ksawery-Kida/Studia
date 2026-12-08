def read_from_file(name):
      with open(name, 'r') as file:
         content = file.read()
      return content

if __name__ == "__main__":
    filename = "example.txt"
    file_content = read_from_file(filename)
    print(file_content)