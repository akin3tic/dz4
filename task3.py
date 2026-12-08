def count_routes(n, blocked):
    def tribonacci(part):
        if part < 0 or part in blocked:
            return 0
        if part == 0:
            return 1
        return tribonacci(part - 1) + tribonacci(part - 2) + tribonacci(part - 3)
    return tribonacci(n)
print(count_routes(3, []))
print(count_routes(4, [2]))
print(count_routes(3, [1, 2]))
print(count_routes(0, []))