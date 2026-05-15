
inputString = input("Please provide any info I will say whether it is a string with only characters or not : ")

if  (inputString.isalpha()) :
    print("Yes, the provided value is a string.")
else:
    print("No, the provided value contains either numbers or special characters")
    notAlphaChars = ""
    for char in inputString:
        if (not char.isalpha()) :
            notAlphaChars = notAlphaChars + "," + char

    print("Below are the non alpha characters you provided in the input")
    print(notAlphaChars)

