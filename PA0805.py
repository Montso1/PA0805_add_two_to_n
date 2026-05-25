1.1 def climb_staircase(P):

result = []

def backtrack(remaining, current_path, last_step):

if remaining == 0

result.appent(list(current_path))

return

if remaining < 0

return

for step in [1, 2, 3]:

if step == last_step:

continue

current_path.append(step)

backtrack(remaining - step, current_path, step)

current_path.pop()

backtrack(P, [], None)

return result

print(climb_staircase(4))