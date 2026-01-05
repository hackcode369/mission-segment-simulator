import matplotlib.pyplot as plt
#inital state
initial_state = {
    "x" : 5.0, #position
    "v" : 10, #velocity
    "t" : 0.0
}
print(initial_state)
def update_state(state, dt):
    new_x = state["x"] + state["v"]*dt
    new_v = state["v"]
    new_t = state["t"] + dt
    
    new_state = {
        "x": new_x,
        "v": new_v,
        "t": new_t
    }
    return new_state
dt = 0.2
def mission_simulator(initial_state, dt, steps):
    trajectory = []
    state = initial_state
    for _ in range(steps):
        trajectory.append(initial_state)
        initial_state = update_state(initial_state,dt)
    return trajectory

dt = 0.2
steps = 20
trajectory = mission_simulator(initial_state,dt, steps)
xs = [s["x"] for s in trajectory]
ts = [s["t"] for s in trajectory]
plt.plot(ts,xs)
plt.xlabel("time")
plt.ylabel("position")
plt.title("Mission Simulator: Constant Velocity")
plt.show()