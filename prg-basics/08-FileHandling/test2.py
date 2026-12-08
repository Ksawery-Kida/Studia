'''
title = "Inception"

with open('movie.txt', 'w') as file:
    file.write(f"Title: {title}\n")    # \n = nowa linia, sam się NIE dodaje


if __name__ == "__main__":
    with open('movie.txt', 'r') as file:
        content = file.read()
        print(content)
'''
"""
original = 'healthy_lifestyle.txt'
target = 'healthy_lifestyle_copy.txt'

with open(original, 'r') as source_file:
    content = source_file.read()
with open(target, 'w') as target_file:
    target_file.write(content)

if __name__ == "__main__":
    with open(target, 'r') as file:
        content = file.read()
        print(content)
"""

src = 'it_company.csv'
dst = 'software_engineer.txt'
job_title = 'Software Engineer'

with open(src) as inp:
    with open(dst,  'w') as out: 
        for line in inp: 
            if job_title in line: 
                out.write(line)

if __name__ == "__main__": 
    with open(dst, 'r') as file: 
        content = file.read() 
        print(content)


