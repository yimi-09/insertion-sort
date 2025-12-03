#insertion sort
#the list of data items
items = [2, 1, 5, 16, 12]
#len checks the number of data items in the list
len_items = len(items)
#external loop
#use definitive loop to visit each data item in the list starting with
#the second data item
for index in range(1, len_items):
#the variable "current" stores the second data item
#which is index 1
    current = items[index]
#now the index is stored in ht variable index 2(swapps them)
    items[index2] = index
#the internal loop
while (items[index2] > 0 and items[index2-1] > current):
    items[index2] = items[index2-1]
    #index 2-1 decrements the number of index by 1 so that it loops
    #until the list is sorted
    index2 = index2-1

#this would store the current data item in tvariable index2
    items[index2] = current

#the data items are now outputed
print(items)
