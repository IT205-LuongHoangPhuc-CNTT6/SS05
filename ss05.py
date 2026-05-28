canh = 5

# for i in range(5):
#     for j in range(5 - i -1):
#         print(" ",end=" ")
#     for z in range (i + 1):
#         print("*", end=" ")
#     print()



# for i in range(5 , 0 , -1):
#     for j in range(i):
#         print("*",end=" ")
#     print()


# Yêu cầu: Kiểm tra số nguyên tố
number = int(input("Nhập vào số: "))
if (number < 2):
    print("Không phải số nguyên tố")
else:
    is_prime = True;
    for i in range(2 , number // 2, 1 ):
        if (number % i == 0):
            print("Không phải số nguyên tố")
            is_prime = False
            break
    if is_prime == True:
        print("là số nguyên tố!")