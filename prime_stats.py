def is_prime(n):
    """
    Checks whether integer n is prime.
    Returns:
      (True, None)          if n is prime (n > 1),
      (False, divisor)      if n is composite,
      (False, None)         if n <= 1.
     
    If n <= 1 = False

    If n <= 1, it’s not prime.

    Otherwise, test d from 2 up to int(n**0.5):
        If n % d == 0, return (False, d).

    If no divisors found, return (True, None).
    """
    if n <= 1:
        return(False, None)

    for d in range(2, int(n**0.5) + 1):     #Starts at 2 because every number is divisable by 1.
        if n % d == 0:
            return(False, d) 

    return(True, None)  
            

def analyze_primes(a, b):
    """
    Analyzes primes in the inclusive range [a, b].
    Returns:
      primes_str (str)   — primes joined by spaces ("" if none),
      count      (int)   — number of primes found,
      total      (int)   — sum of those primes.
    If a >= b or b <= 1, returns ("", 0, 0).
    
    If a >= b or b <= 1, return empty results.

    Loop n from a to b:
        Call is_prime(n).
        If prime, append str(n) + " " to primes_str, increment count, add to total.

    After the loop, trim trailing space from primes_str if any primes found.

    """
    primes_str = ""
    count = 0
    total = 0

    if a >= b or b <= 1:
        return("", 0, 0)
    
    for n in range(a, b + 1):    #Loops starting from a and ends before b. Add the +1 to include the number assigned to "b" in the range  
        result = is_prime(n)
        if result[0]:
            primes_str += str(n) + " "      #Adds the number as a string and includes a space
            count = count + 1
            total = total + n
            
        
    if count > 0:
        primes_str = primes_str[:-1]        #Removes the extra space learned from previous assessment.

    return(primes_str, count, total)


a = 10
b = 30
result = analyze_primes(a, b)

print(result)
