from typing import Dict

# global registry of queues
queues: Dict[str, "Queue"] = {}


class Queue:
    def __init__(self):
        self.messages = []


def create_queue(name: str) -> Queue:
    """Create a queue if it doesn't exist; otherwise return existing one."""
    if name in queues:
        return queues[name]
    
    q = Queue()
    queues[name] = q
    return q
