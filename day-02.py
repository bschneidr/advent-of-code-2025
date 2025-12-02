import re

# Read in the data
with open("data/day-2-input.txt") as file:
  range_strings = file.read().replace("\n", "").split(",")

# Structure ranges as a list of tuples
ranges = [tuple(range_string.split("-")) for range_string in range_strings]

# Get regular expressions needed for each part
part_1_regex = "^(\\d+)\\1$"
part_2_regex = "^(\\d+)\\1+$"

# Check each value in each range
part_1_answer = 0
part_2_answer = 0
for range_start, range_end in ranges:
  for current_number in range(int(range_start), int(range_end) + 1):
    is_invalid_part_1 = bool(re.search(pattern = part_1_regex, string = str(current_number)))
    is_invalid_part_2 = bool(re.search(pattern = part_2_regex, string = str(current_number)))
    if is_invalid_part_1:
      part_1_answer += current_number
    if is_invalid_part_2:
      part_2_answer += current_number

# Display the answer
print(f"Part 1 answer: {part_1_answer}")
print(f"Part 2 answer: {part_2_answer}")