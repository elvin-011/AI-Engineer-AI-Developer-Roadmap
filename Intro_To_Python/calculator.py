x = int(input("What is x:"))
y = int(input("What is y:"))

z=x+y
print(z)

c = float(input("What is c:"))
d = float(input("Whats is d:"))

f= c+d
f=round(f,2)                #rounds the floating decimal to two decimal places.
print(c)
print(f"{c:.2f}")         #prints the floating decimal to two decimal places using f string formatting

print(f"{f:,}")

def main():
    n=int(input("What is n:"))
    print("n sqaure is:",sqaure(n))

def sqaure(x):
    return x*x

main()