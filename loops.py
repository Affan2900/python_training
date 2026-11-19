

# Else is attahced with the loop, hence it runs when loop 
# completes without hitting 'break'
for i in range(10):
    print(i)
    break
else:
    print("Loop completed without break")

