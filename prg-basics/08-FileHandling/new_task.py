import queue 

files_to_process = queue.Queue()


while True: 
    print('1. Add file to print')
    print('2. print out the files')
    print('0. quit')
    menu = input('Enter your choice: ')


    if menu == '1':
        file_to_print = input('Enter the file name to print: ')
        files_to_process.put(file_to_print)
        print(f'file {file_to_print} added to the print queue')
    
    elif menu == '2':
        if files_to_process.empty():
            print('No files to print.')
        while not files_to_process.empty():
                file_to_print = files_to_process.get()
                print(f'Printing file: {file_to_print}')
          

    elif menu == '0': 
        break


