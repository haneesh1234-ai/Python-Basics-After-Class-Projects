#1-----------------------------------------------------------------------------------------------

strHeader = """This program helps you to find your childs class based on age.
Please enter your child age below : 
 """

childAge = int(input(strHeader));

if (childAge == 0) :
    print("Let him first crawl, walk and talk.")
elif (childAge < 3) :
    print("Please wait for " + str(3 - childAge) + " year(s)")
elif (childAge == 3) :
    print("Your child should be in Nursery now.")
elif (childAge == 3) :
    print("Your child should be in PP1 now.")
elif (childAge == 5) :
    print("Your child should be in PP2 now.")
elif (childAge > 5 and childAge < 16) :
    print("Your child should be in " + str(childAge - 5) + " class")
else :
    print("Your child should be completing his/her schooling by now!!!")

#2-----------------------------------------------------------------------------------------------
#secret code.py


code = input("pls enter code to know its secret code form only lowercase , spoilers only till leter j")
if (code == 'a') :
    print("./\.,.")

elif (code == "b") :
    print("the secret code for the alphabet u entered is : .|}.,.")

elif (code == "c") :
    print("the secret code for the alphabet u entered is : .(.,.")

elif (code == "d") :
    print("the secret code for the alphabet u entered is : .|).,.")

elif (code == "e") :
    print("the secret code for the alphabet u entered is : .|-=.,.")

elif (code == "f") :
    print("the secret code for the alphabet u entered is : .|-.,.")

elif (code == "g") :
    print("the secret code for the alphabet u entered is : .(-.,.")

elif (code == "h") :
    print("the secret code for the alphabet u entered is : .|-|.,.")

elif (code == "i") :
    print("the secret code for the alphabet u entered is : ..;,.")

elif (code == "j") :
    print("the secret code for the alphabet u entered is : .(.;/,.")

else :
    print("enter approproate information or GET OUTA HERE MAN GET OUTA HERE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
