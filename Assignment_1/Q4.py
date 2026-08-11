#write a program to enter p,t,r and calculate simple interest

p = int(input('enter amount of principal'))
t = int(input('enter time(year)'))
r = int(input('enter intrest'))

si = (p*t*r)/100

print(f'diplay simple interest',si)