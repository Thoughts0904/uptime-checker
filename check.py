with open("sites.txt") as file:
     for line in file:
         url = line.strip()
         print(url)