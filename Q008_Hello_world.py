# 8. Find the last digit of a non-negative integer.
a = int(input("Enter the value of a:"))
digit = a%10
print("The last digit is :" , digit)




# concept of these type of question
'''

Operation	       Purpose	                Example
a %  10	      Extract last digit	        1234 → 4
a // 10	      Remove last digit	            1234 → 123
a %  100      Extract last two digits	    1234 → 34
a %  1000	  Extract last three digits	    1234 → 234
a %  2	      Check even or odd	            1234 → 0


'''        

