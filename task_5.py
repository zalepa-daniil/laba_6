line1 = input()
line2 = input()

set_a = set(map(int, line1.split()))
set_b = set(map(int, line2.split()))

diff_a = set_a - set_b
diff_b = set_b - set_a

print(*sorted(diff_a))
print(*sorted(diff_b))


