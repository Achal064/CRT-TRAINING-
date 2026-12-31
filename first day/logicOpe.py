attend = float(input("attend btao: "))
ctc = float(input("ctc batao: "))
if (attend>75 or ctc>5):
    if (attend<75):
        print("extra class lga")
    else:
        print('hold')
    
elif (attend>=75 and ctc>=5):
    print("placement done")

else:
    print("not eligible")