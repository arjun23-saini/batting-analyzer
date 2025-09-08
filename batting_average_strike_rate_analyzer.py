num_matches = int(input("How many innings? "))
player_name = input("Enter the player's name:").strip().title()
runs_list = []
balls_list = []
fours_list = []
sixes_list = []
outs_list = []

for i in range(num_matches):
	print(f"\nInnings {i+1}")
	runs = int(input("Enter runs scored:"))
	balls = int(input("Entrer balss faced:"))
	fours = int(input("Enter how many you've smashed fours:"))
	sixes = int(input("Enter how many you've smashed sixes: "))

out_input = (input("Were you out? (y/n): ")).strip().lower()

was_out = True if out_input == "y" else False

runs_list.append(runs)
balls_list.append(balls)
fours_list.append(fours)
sixes_list.append(sixes)
outs_list.append(was_out)


total_runs = sum(runs_list)
total_balls = sum(balls_list)
total_fours = sum(fours_list)
total_sixes = sum(sixes_list)
total_outs = sum(1 for out in outs_list if out == True)

if total_outs > 0:
	average = total_runs / total_outs
else:
	average = total_runs  # If never out, average is total runs

strike_rate = (total_runs / total_balls) * 100 if total_balls > 0 else 0

	
print(f"\nBatting Stats Summary for {player_name}:")
print(f"Total Runs: {total_runs}")
print(f"Total Balls Faced: {total_balls}")
print(f"Dismissals: {total_outs}")
print(f"Batting Average: {average:.2f}")
print(f"Strike Rate:{strike_rate:.2f}")
				