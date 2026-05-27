#create a program to check the ascii value of the givene charecter
pie = input("""
do u want to learn what does ASCII mean and an example for your self enter yes if u want to or no if u dont
 rule : only lowercase alphabets  : """)

if (pie == "yes" ) :
    print("""
    ASCII stands for American Standard Code for Information Interchange.
It is a system computers use to turn letters, numbers, and symbols into numbers so computers can understand them.

For example:

A = 65
B = 66
a = 97
1 = 49
! = 33

So when you type text, the computer stores numbers behind the scenes.

Example:

Character	ASCII Number
H	72
i	105
!	33

“Hi!” in ASCII becomes:

72 105 33

ASCII includes:

Capital letters (A-Z)
Small letters (a-z)
Numbers (0-9)
Symbols (@ # $ % &)
Special keys like Enter and Space""")
    tie = input("do u want an example enter yes or no only lower case")
    if (tie == "yes") :
        character = input("pls enter a word yo show the ascii form of it")
        ascii_value = ord(character)
        print("the ascii value is : ",ascii_value)
        print("have a nice day ,and i hope u understood and learn a new thing today")
    else :
        print("ok fine then have a good day😀")
else :
    print("okay then bye")