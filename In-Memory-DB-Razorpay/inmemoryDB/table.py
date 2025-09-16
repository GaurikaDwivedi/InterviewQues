from typing import Dict, List, Set
from .exceptions import SchemaError, ConstraintError
from .index import Index

class Table:
    def __init__(self, name: str, columns: List[str]):
        if "id" in columns:
            raise SchemaError("'id' column is reserved and automatically added.")

        if len(columns) != len(set(columns)):
            raise SchemaError("Duplicate column names not allowed.")

        self.name = name
        self.columns = columns
        self.rows: Dict[int, Dict[str, str]] = {}
        self.next_id = 1
        self.indexes: Dict[str, Index] = {}

    def insert_row(self, values: List[str]) -> int:
        if len(values) != len(self.columns):
            raise SchemaError("Values count does not match table schema.")

        row_id = self.next_id
        self.next_id += 1

        row = {"id": str(row_id)}
        for i in range(len(self.columns)):
            col = self.columns[i]
            val = values[i]
            if not isinstance(val, str):
                raise SchemaError("All values must be strings.")
            row[col] = val

        self.rows[row_id] = row

        for col in self.indexes:
            self.indexes[col].add(row[col], row_id)

        return row_id

    def update_row_by_id(self, row_id: int, updates: Dict[str, str]) -> int:
        if row_id not in self.rows:
            return 0

        row = self.rows[row_id]

        for col, val in updates.items():
            if col == "id":
                raise ConstraintError("Cannot update 'id'.")
            if col not in self.columns:
                raise SchemaError(f"Unknown column: {col}")
            if not isinstance(val, str):
                raise SchemaError("All fields must be string.")

        for col in updates:
            if col in self.indexes:
                self.indexes[col].remove(row[col], row_id)

        for col, val in updates.items():
            row[col] = val
            if col in self.indexes:
                self.indexes[col].add(val, row_id)

        return 1

    def delete_rows(self, where: Dict[str, str]) -> int:
        ids_to_delete = self._select_ids(where)
        count = 0
        for rid in ids_to_delete:
            if rid in self.rows:
                row = self.rows[rid]
                for col in self.indexes:
                    self.indexes[col].remove(row[col], rid)
                del self.rows[rid]
                count += 1
        return count

    def create_index(self, column: str) -> None:
        if column not in self.columns:
            raise SchemaError(f"Unknown column: {column}")
        if column in self.indexes:
            return

        idx = Index(column)
        for rid, row in self.rows.items():
            idx.add(row[column], rid)
        self.indexes[column] = idx

    def _select_ids(self, where: Dict[str, str]) -> Set[int]:
        if not where:
            return set(self.rows.keys())

        if "id" in where:
            try:
                rid = int(where["id"])
            except ValueError:
                return set()
            return {rid} if rid in self.rows else set()

        if len(where) == 1:
            for col, val in where.items():
                if col in self.indexes:
                    ids = self.indexes[col].lookup(val)
                    return {rid for rid in ids if self._row_matches(self.rows[rid], where)}

        return {rid for rid, row in self.rows.items() if self._row_matches(row, where)}

    @staticmethod
    def _row_matches(row: Dict[str, str], where: Dict[str, str]) -> bool:
        for col, val in where.items():
            if row.get(col) != val:
                return False
        return True
