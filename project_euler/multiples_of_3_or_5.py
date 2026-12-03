"""If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3,5, 6 and 9. 
The sum of these multiples is 23. Find the sum of all the multiples of 3 or 5 below 1000."""

def sum_all_multiples(end):
    total = 0
    for number in range(end):
        if number % 3 == 0 or number % 5 == 0:
            total += number
    return total

if __name__ == "__main__":
    end = 1000
    print(sum_all_multiples(end))

#software testing: writing test for your python write a series of tests 
# if I give you A and does it work? 

#TODO: try list comprehension for this exercise