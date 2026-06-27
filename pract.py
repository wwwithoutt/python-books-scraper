with open('proxy.txt') as file:
    proxy = ''.join(file.readlines()).strip().split('\n')
    print(proxy)