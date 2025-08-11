import matplotlib.pyplot as plt

# To calculate communication complexity, multiply the team size (ts) by the
# number of people a team member needs to communicate with.
# Communication channels are two-way, so divide the result by two.
#
# cc = communication complexity, the number of team mates an individual must communicate with to maintain the shared pool of knowledge.
# ts = the number of people on a team
# cn = ts - 1, the number of communication channels for each team member
#
# cc = (ts * cn) / 2
#
# bash one-liner for generating the points
#   for ts in {1..20}; do echo "${ts}: $(((${ts} * (${ts} -1))/2))"; done

def main():
    # Generate points
    team_size = range(1, 26)
    xs = [ts for ts in team_size]
    ys = [((ts * (ts - 1)) / 2) for ts in team_size]

    # Plot points
    plt.plot(xs ,ys)

    # x & y axis names
    plt.xlabel('Team Size')
    plt.ylabel('Complexity')

    # Graph title
    plt.title('Communcation Complexity')

    # Show graph
    plt.show()

if __name__ == "__main__":
    main()
