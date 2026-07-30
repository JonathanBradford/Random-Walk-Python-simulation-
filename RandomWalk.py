import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import random

#Nicer format for plot
plt.style.use('seaborn-v0_8') 

#Possible spots for the King to take
move_options = ((-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0))
TRIALS = 10000

num_steps = (10, 100, 1000) #Steps accounted for are 10, 50, and 100

# ---- Initialize variables ---- #

#Average values for each step length
ave_x_pos = []
ave_y_pos = []
ave_distance = []
ave_euc_distance = []

#Store finals values for statistics
final_x_data = []
final_y_data = []
final_euc_distance_data = []
final_distance_data = []
example_trial_run_x = []
example_trial_run_y = []

for steps in num_steps: #10, 50, 100 steps

    #For middle calculations
    x_positions = []
    y_positions = []
    euclidean_distances = []
    distances = []

    for _ in range(TRIALS):
        total_distance = 0
        move_setx = [0]
        move_sety = [0]

        #Perform complete walk
        for _ in range(steps): 
            new_spot = move_options[random.randint(0,7)] #New_spot is an x and y coord (x, y)

            new_spotx = move_setx[-1] + new_spot[0] #Update to new positions
            new_spoty = move_sety[-1] + new_spot[1]

            total_distance += ((new_spot[0] ** 2) + (new_spot[1] ** 2)) ** 0.5 #Add distance traveled from step
            move_setx.append(new_spotx)
            move_sety.append(new_spoty)
        
        x_positions.append(new_spotx)
        y_positions.append(new_spoty)
        euclidean_distances.append(((move_setx[-1] ** 2) + (move_sety[-1] ** 2)) ** 0.5) # ( x^2 + y^2 ) ^ 1/2
        distances.append(total_distance)

    #Store an example trial
    example_trial_run_x.append(move_setx)
    example_trial_run_y.append(move_sety)

    #Store final lists
    final_x_data.append(x_positions)
    final_y_data.append(y_positions)
    final_euc_distance_data.append(euclidean_distances)
    final_distance_data.append(distances)

    #Get the averages of postion, euclidean distance, and total distance for the step length
    ave_x_pos.append(sum(x_positions) / TRIALS)
    ave_y_pos.append(sum(y_positions) / TRIALS)
    ave_euc_distance.append(sum(euclidean_distances) / TRIALS)
    ave_distance.append(sum(distances) / TRIALS)

step_size = int(input(f"What step size do you want an example of? ({num_steps[0]}: 0), ({num_steps[1]}: 1), ({num_steps[2]}: 2)\n"))

print(f"\n\nSteps In Random Walk:    \t\t{round(num_steps[0], 3)} \t\t{round(num_steps[1], 3)} \t\t{round(num_steps[2], 3)}")
print(f"Average x-value:         \t\t{round(ave_x_pos[0], 3)} \t\t{round(ave_x_pos[1], 3)} \t\t{round(ave_x_pos[2], 3)}")
print(f"Average y-value:         \t\t{round(ave_y_pos[0], 3)} \t\t{round(ave_y_pos[1], 3)} \t\t{round(ave_y_pos[2], 3)}")
print(f"Average Euc. Distance:   \t\t{round(ave_euc_distance[0], 3)} \t\t{round(ave_euc_distance[1], 3)} \t\t{round(ave_euc_distance[2], 3)}")
print(f"Average Total Distance:  \t\t{round(ave_distance[0], 3)} \t\t{round(ave_distance[1], 3)}\t\t{round(ave_distance[2], 3)}")


#Make plot
plt.plot(example_trial_run_x[step_size], example_trial_run_y[step_size])
plt.plot(0, 0, 'ko', label="Start Point")
plt.plot(example_trial_run_x[step_size][-1], example_trial_run_y[step_size][-1], 'go', label="End Point")
plt.title(f"Random Walk with {num_steps[step_size]} Steps")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()

#Heatmap for 10 steps
heatmap = plt.hist2d(final_x_data[0], final_y_data[0], bins = (20, 20), range = [[-10, 10], [-10, 10]], cmap = "viridis")
#Add colorbar
cbar = plt.colorbar(heatmap[3])
cbar.set_label("Density")
#Axis and Title
plt.xlabel("X-axis")
plt.ylabel("Y-axs")
plt.title(f"Heatmap of {num_steps[0]} steps trials")
plt.show()

#Heatmap for 100 steps
heatmap = plt.hist2d(final_x_data[1], final_y_data[1], bins = (40, 40), range = [[-40, 40], [-40, 40]], cmap = "viridis")
#Add colorbar
cbar = plt.colorbar(heatmap[3])
cbar.set_label("Density")
#Axis and Title
plt.xlabel("X-axis")
plt.ylabel("Y-axs")
plt.title(f"Heatmap of {num_steps[1]} steps trials")
plt.show()

#Heatmap for 1000 steps
heatmap = plt.hist2d(final_x_data[2], final_y_data[2], bins = (100, 100), range = [[-150, 150], [-150, 150]], cmap = "viridis")
#Add colorbar
cbar = plt.colorbar(heatmap[3])
cbar.set_label("Density")
#Axis and Title
plt.xlabel("X-axis")
plt.ylabel("Y-axs")
plt.title(f"Heatmap of {num_steps[2]} steps trials")
plt.show()

#Histogram
fig1, axs1 = plt.subplots(1, 3, figsize = (10,4))
axs1[0].hist(final_euc_distance_data[0])
axs1[0].set_title(f"{num_steps[0]} Steps")
axs1[0].set_xlabel("Euclidean Distance")
axs1[0].set_ylabel("Frequency (10,000 trials)")
axs1[1].hist(final_euc_distance_data[1])
axs1[1].set_title(f"{num_steps[1]} Steps")
axs1[2].hist(final_euc_distance_data[2])
axs1[2].set_title(f"{num_steps[2]} Steps")
plt.tight_layout()
plt.show()