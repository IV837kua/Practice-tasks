import random
from array import array
spysok = list(range(10, 21))
print("Початковий список:", spysok)
masyv = array('i', spysok)
random.shuffle(masyv)
print("Масив у випадковому порядку:", masyv)
