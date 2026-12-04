
# def combine_list (list1,list2):
#     combine = list1 + list2
#     print(combine)
# list1 = [1,2,3,4]
# list2 = ["Red","Green","Black"]
# combine_list(list1,list2)



# def check_elements(list_a,list_b):
#     for i in list_a:
#         if i in list_b:
#             print(i)
#
# list_a = [1, 2, 3, 4]
# list_b = [3, 4, 5, 6, 7]
# check_elements(list_a,list_b)


# def isPalindrome(list):
#     reverse_list =[]
#     for elem in list:
#         reverse_list.insert(0,elem)
#     if list == reverse_list:
#         print("palindrome")
#     else:
#         print("not palindrome")
#
# a = [1,2,3,2,1]
# b = [1,2,3,4,5]
# isPalindrome(a)
# isPalindrome(b)

#ikinci versiyon
# def isPalindrome(list):
#     if list[::-1] == list:
#        print("palindrome")
#     else:
#         print("not palindrome")
#
# a = [1,2,3,2,1]
# b = [1,2,3,4,5]
# isPalindrome(a)
# isPalindrome(b)



# def second_largest(list):
#     largest = max(list)
#     second = None# 0 vermiyoz çünkü eksili sayılar olabilir 0 ikinci büyük olabilir
#     for n in list:
#         if n != largest:
#             if second == None or n > second:
#                 second = n
#     return second
# list = [1,2,3,4,5,20]
# print(second_largest(list))


# def filter_range(list):
#     result = []
#     for i in list:
#         if 10<= i <= 50:
#             result.append(i)
#     return result
# list = [1,2,45,67,3,11,90,46]
# print(filter_range(list))

# sınav soruları
#soru1
# def interleaveString(string1,string2):
#     result= ""
#     for i in range(len(string1)):
#         result += string1[i] +string2[i]
#     return result
# print(interleaveString("cat","dog"))

#soru2
# def factorial(n):
#     result=1
#     for i in range(1,n+1):
#         result *= i
#     return result
# def isStrong(n):
#     total = 0
#     for digit in str(n):# for ile gezebilmek için stringe dönüştürdük sonra tekrar int e çevirdik
#         total += factorial(int(digit))
#     return total == n
# print(isStrong(145))

#soru 3
# passed= 0
# failed=0
# total =0
# count =0
# score = int (input("Enter score:"))
# while score!= -1:
#      if score >= 60:
#          passed += 1
#      else:
#         failed +=1
#      total += score
#      count += 1
#      score =int(input("enter score:"))
# print("passed:",passed)
# print("passed:", passed)
# if count == 0:
#      print("no score entered")
# else:
#      print("average:" ,total/count)








