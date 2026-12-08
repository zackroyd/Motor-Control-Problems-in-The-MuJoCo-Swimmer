import matplotlib.pyplot as plt
import json

def getRewardsVelocitiesFromJSON(jsonfilepath:str):
    with open(jsonfilepath, 'r') as jsonfile:
        decoded = json.load(jsonfile)
        return decoded['rewards'], decoded['velocities']


def addToPlot(jsonfilepath:str, axis, label:str):
    rew1, vel1, = getRewardsVelocitiesFromJSON(jsonfilepath)
    axis[0].plot(rew1, label=label)
    axis[1].plot(vel1, label=label)


def main(numJoints:int):
    path1 = f"DDPGSwimmerResults/training_metrics_swimmer_{numJoints}joints.json"
    path2 = f"PPOSwimmerResults/swimmer_{numJoints}joints.json"
    fig, axes = plt.subplots(1, 2, figsize=(10,4))
    axes[0].set_xlabel("Episode")
    axes[0].set_ylabel("Rewards")
    axes[1].set_xlabel("Episode")
    axes[1].set_ylabel("Velocity")
    addToPlot(path1, axes, "DDPG")
    addToPlot(path2, axes, "PPO")
    axes[0].legend()
    axes[1].legend()
    plt.show()
    fig.savefig(f"ExportedFigures/SwimmerSize{numJoints}")


def calcMean(items):
    sum = 0
    total = 0
    for i in items:
        total += 1
        sum += i
    return sum / total


def getAverageYValue(jsonPath:str, key:str):
    with open(jsonPath, 'r') as jsonFile:
        decoded = json.load(jsonFile)
        averageLastVelocities = calcMean(decoded[key][-10:])
        return averageLastVelocities


def getYValues(jsonPathStart:str, jsonPathEnd:str, sizes:list, key:str):
    yValues = []
    for size in sizes:
        yValues.append(getAverageYValue(jsonPathStart + str(size) + jsonPathEnd, key))
    return yValues


def generateAveragePlot(key:str):
    PPOJsonStart = "PPOSwimmerResults/swimmer_"
    PPOJsonEnd = "joints.json"
    DDPGJsonStart = "DDPGSwimmerResults/training_metrics_swimmer_"
    DDPGJsonEnd = "joints.json"
    sizes = [2, 4, 8, 16]
    ppoYValues = getYValues(PPOJsonStart, PPOJsonEnd, sizes, key)
    ddpgYValues = getYValues(DDPGJsonStart, DDPGJsonEnd, sizes, key)
    plt.plot(sizes, ppoYValues, label='PPO')
    plt.plot(sizes, ddpgYValues, label='DDPG')
    plt.xlabel("Swimmer Size")
    plt.ylabel(key.capitalize())
    plt.title(f"Average {key.capitalize()} Over Last 10 Episodes In Each Algorithm")
    plt.legend()
    plt.savefig(fname=f'{key} fig')
    plt.show()
    
    

    
if __name__ == '__main__':
    main(2)
    main(4)
    main(8)
    main(16)
    generateAveragePlot("rewards")
    generateAveragePlot("velocities")