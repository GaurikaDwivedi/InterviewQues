from typing import Dict, Set

class Index:
    """
    Simple equality index on a single column.
    Maintains value -> set(row_id) mapping.
    """
    def __init__(self, column: str):
        self.column = column
        self.value_to_ids: Dict[str, Set[int]] = {}

    def add(self, value: str, row_id: int) -> None:
        if value not in self.value_to_ids:
            self.value_to_ids[value] = set()
        self.value_to_ids[value].add(row_id)

    def remove(self, value: str, row_id: int) -> None:
        if value in self.value_to_ids:
            ids = self.value_to_ids[value]
            if row_id in ids:
                ids.remove(row_id)
            if not ids:
                del self.value_to_ids[value]

    def lookup(self, value: str) -> Set[int]:
        if value in self.value_to_ids:
            return set(self.value_to_ids[value])
        return set()
