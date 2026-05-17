print "Content-Type: text/plain"
print ""

# Calculate the first 10 Fibonacci numbers
fib = [0, 1]
while len(fib) < 10:
    fib.append(fib[-1] + fib[-2])

# Display them
print "The first 10 elements of the Fibonacci series are:"
print ", ".join(map(str, fib))