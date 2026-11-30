from dataclasses import dataclass, field

@dataclass
class Packet:
    packet_id: int
    source: str
    destination: str
    path: list[str] = field(default_factory=list)
    hop_count: int = 0
    total_cost: int = 0
    delivered: bool = False
