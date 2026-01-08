# ...existing code...
print("hello world!")
# ...existing code...

def is_prime(n: int) -> bool:
    """Return True if n is prime (simple trial division)."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primes_up_to(n: int) -> list[int]:
    """Return list of primes <= n using the Sieve of Eratosthenes."""
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]
    limit = int(n**0.5)
    for p in range(2, limit + 1):
        if sieve[p]:
            for multiple in range(p * p, n + 1, p):
                sieve[multiple] = False
    return [i for i, ok in enumerate(sieve) if ok]

def main():
    print("Prime tool: 1) check 2) list up to n 3) quit")
    while True:
        cmd = input("> ").strip()
        if cmd in ("3", "quit", "q"):
            break
        if cmd in ("1", "check"):
            try:
                n = int(input("n: ").strip())
                print(f"{n} is prime: {is_prime(n)}")
            except ValueError:
                print("Invalid integer")
        elif cmd in ("2", "list"):
            try:
                n = int(input("n: ").strip())
                print(primes_up_to(n))
            except ValueError:
                print("Invalid integer")
        else:
            print("Unknown command (use 1/check, 2/list, 3/quit)")

if __name__ == "__main__":
    main()