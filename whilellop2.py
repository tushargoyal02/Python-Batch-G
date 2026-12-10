
a=0
num=1784
while(num!=0):
    rem=num%10
    num=num//10
    if(a<rem):
        a=rem
    print("Reminder:", rem, "Number is:", num, "Maximum:",a)

