numbers=[1,2,3,4,5,6]
even_squares=[n**2 for n in numbers
              if n%2==0]

print(even_squares)


nums=[2,3,4,5,6]
odd_squares=[n**2 for n in numbers if n%2==1]

print(odd_squares)