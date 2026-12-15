n = int(input("Enter the n:"))
def is_prime(num):
    factors = 0
    for i in range(1,num+1):
        if num % i ==0:
            factors += 1
    if factors == 2:
        return True
    else:
        return False        
            
    
primelist=[i for i in range(2,n+1) if is_prime(i)]
print(primelist)