
from router import Router

r1 = Router("R1")

r1.add_neighbor("R2", 4)
r1.add_neighbor("R3", 2)

r1.display_neighbors()

print("Removing R2...")

r1.remove_neighbor("R2")

r1.display_neighbors()
