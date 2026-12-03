fee = 1500
rate = 4.5
gym_name = "FitZone"
is_open = True
workouts = ["squats", "deadlifts", "bench press"]
trainer = {"name": "Rohan", "age": 32}

print("Type of fee:", type(fee))
print("Type of rate:", type(rate))
print("Type of gym_name:", type(gym_name))
print("Type of is_open:", type(is_open))
print("Type of workouts:", type(workouts))
print("Type of trainer:", type(trainer))

fee_copy = fee
print("id(fee):", id(fee))
print("id(fee_copy):", id(fee_copy))

fee_copy = 1800
print("id(fee) after change:", id(fee))
print("id(fee_copy) after change:", id(fee_copy))