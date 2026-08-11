#write a program to enter p,t,r and compound interest

p = int(input('enter amount of principle'))
t = int(input('enter a time(year)'))
r = int(input('enter rate of interest'))

ci = p*(1+r/100)**t-p

print('compound interest is',ci)