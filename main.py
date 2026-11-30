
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
    import random
    import time
    from visualizer import visualize_network

    print('1. Fixed topology\n2. Random topology')
    choice = input('Topology: ').strip()
    if choice == '1':
        network = build_network()
    elif choice == '2':
        try:
            n = int(input('Router count (10-20): '))
            if not 10 <= n <= 20:
                raise ValueError('Choose 10-20 routers')
            network = Network.generate_random(n)
        except ValueError as exc:
            print(exc)
            return
    else:
        return

    network.recompute()
    last = None
    packet_id = 0
    while True:
        print('\n1. Topology  2. Routing table  3. Forward packet  4. Random link failure  5. Visualize  0. Exit')
        command = input('Command: ').strip()
        try:
            if command == '1':
                network.display_topology()
            elif command == '2':
                network.routers[input('Router: ').upper().strip()].display_table()
            elif command == '3':
                source = input('Source: ').upper().strip()
                destination = input('Destination: ').upper().strip()
                packet_id += 1
                last = network.forward(source, destination, packet_id)
            elif command == '4':
                source = input('Comparison source: ').upper().strip()
                destination = input('Comparison destination: ').upper().strip()
                print('Before:')
                packet_id += 1
                network.forward(source, destination, packet_id)
                delay = random.uniform(0.5, 2.0)
                print(f'Waiting {delay:.2f} seconds for simulated failure...')
                time.sleep(delay)
                a, b, cost = network.random_failure()
                print(f'Failed link: {a}-{b} (cost {cost})')
                network.recompute()
                network.routers[source].display_table()
                print('After:')
                packet_id += 1
                last = network.forward(source, destination, packet_id)
            elif command == '5':
                visualize_network(network, last.path if last else None, animate=bool(last))
            elif command == '0':
                break
            else:
                print('Unknown command')
        except (KeyError, ValueError, RuntimeError) as exc:
            print(f'Error: {exc}')


if __name__ == '__main__':
    main()
