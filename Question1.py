#Approach is to generate a list that we can use to populate the fucntion first then we will arrange the function in descending order so that we can capture the second largest number which should now be at index 1 of the list.


import random
#this will import a liblary to help generate random numbers for the list.

def highest_num(list_input):       #function definition with one parameter that takes in the list.
    list_input.sort(reverse=True)  # this uses the function .sort() to sort the list, the "reverse=True" reverses the list to arrange the list in descending order.
    return list_input[1]    #this returns the second item in the rearranged list


sample_list = random.sample(range(1,100), 50) #generates a random list of length 50 with numbers ranging between 1 and 100.

test = highest_num(sample_list)    #calling the function and assigning the result to a variable "test"
print(f'{test}') #the result is printed

