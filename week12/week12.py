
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