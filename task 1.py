import math
silver = 96
gold = 96/16
silverPrice = 48
profit = int(input())
goldPrice = int(((profit-(silver*silverPrice))/gold))
print(goldPrice)