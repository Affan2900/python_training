# Else is attahced with the loop, hence it runs when loop 
# completes without hitting 'break'
for i in range(10):
    print(i)
    break
else:
    print("Loop completed without break")


# Python is neither Pass by Value or Pass by Reference, instead it is Pass by By Object Reference or Call by Sharing
# Mutation is visible to the Caller
def add_item(lst):
    lst.append(4)

nums = [1, 2, 3]
add_item(nums)
print(nums)       # [1, 2, 3, 4]

# Rebinding is not visible, because it just rebinds the local name
def replace(lst):
    lst = [99]    # local name now points to a new list

nums = [1, 2, 3]
replace(nums)
print(nums)       # [1, 2, 3]: caller's name is unchanged

# IMMUTABLE args can't be changed in place so they LOOK LIKE PASS BY VALUE

# LIST COMPREHENSION
sqlist = [x * x for x in range(1, 11) if x % 2 != 0]
print(sqlist) # [1, 9, 25, 49, 81]