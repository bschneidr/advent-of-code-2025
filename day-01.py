from copy import deepcopy

# Read in the data
with open('data/day-1-input.txt') as f:
  instructions = f.read().splitlines()

# Define a function to update the current location based on an instruction
def turn_dial(current_location, instruction):
  new_location = deepcopy(current_location)
  direction = instruction[:1] 
  clicks = int(instruction[1:])

  if direction == 'L':
    sign = -1
  elif direction == 'R':
    sign = 1

  n_passes_zero = 0
  click = 0
  while abs(click) < clicks:
    click += sign
    new_location = (new_location + sign) % 100
    if (new_location == 0):
      n_passes_zero += 1
  if (new_location == 0):
    ends_at_zero = 1
  else:
    ends_at_zero = 0
    
  return new_location, n_passes_zero, ends_at_zero

# Iterate through the instructions
# and count the number of times the dial is at zero
current_location = 50
n_passes_zero = 0
n_ending_at_zero = 0
for instruction in instructions:
  current_location, current_zero_passes, ends_at_zero = turn_dial(current_location, instruction)
  n_passes_zero += current_zero_passes
  n_ending_at_zero += ends_at_zero

# Obtain and display the password
part_1_password = n_ending_at_zero
part_2_password = n_passes_zero
print(f"Part 1 Password: {part_1_password}")
print(f"Part 2 Password: {part_2_password}")