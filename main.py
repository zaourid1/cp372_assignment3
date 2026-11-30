
from network import Network


def build_network():

    network = Network()

    # TODO 1: Use a for loop to create routers
    # R1, R2, ..., R10
    for i in range(1,11):
        router_id = f"R{i}"
        network.add_router(router_id)



    links = [
        ("R1", "R2", 4),
        ("R2", "R3", 3),
        ("R3", "R4", 6),
        ("R4", "R5", 2),
        ("R6", "R7", 2),
        ("R7", "R8", 4),
        ("R8", "R9", 1),
        ("R9", "R10", 5),
        ("R1", "R6", 3),
        ("R2", "R7", 5),
        ("R3", "R8", 2),
        ("R4", "R9", 4),
        ("R5", "R10", 3),
        ("R1", "R7", 6),
        ("R3", "R9", 3)
    ]

    # TODO 2: Iterate through links
    # and call network.add_link()
    for link in links:
        network.add_link(*link)

    return network


def main():

    network = build_network()

    print("===== NETWORK TOPOLOGY =====")

    network.display_topology()


if __name__ == "__main__":
    main()
