from typing import Dict, List, Optional
from .exceptions import TableExistsError, TableNotFoundError, SchemaError
from .table import Table

class DataStore:
    def __init__(self):
        self.tables: Dict[str, Table] = {}

    def createTable(self, table_name: str, columns: List[str]) -> None:
        if table_name in self.tables:
            raise TableExistsError(f"Table '{table_name}' already exists.")
        self.tables[table_name] = Table(table_name, columns)

    def deleteTable(self, table_name: str) -> None:
        if table_name not in self.tables:
            raise TableNotFoundError(f"Table '{table_name}' not found.")
        del self.tables[table_name]

    def createIndex(self, table_name: str, column: str) -> None:
        table = self._get_table(table_name)
        table.create_index(column)

    def insertRow(self, table_name: str, values: List[str]) -> int:
        table = self._get_table(table_name)
        return table.insert_row(values)

    def updateRow(self, table_name: str, updates: Dict[str, str]) -> int:
        table = self._get_table(table_name)
        if "id" not in updates:
            raise SchemaError("updateRow requires 'id'.")
        try:
            row_id = int(updates["id"])
        except ValueError:
            raise SchemaError("'id' must be an integer string.")
        updates_wo_id = {k: v for k, v in updates.items() if k != "id"}
        return table.update_row_by_id(row_id, updates_wo_id)

    def updateRowsWhere(self, table_name: str, where: Dict[str, str], updates: Dict[str, str]) -> int:
        table = self._get_table(table_name)
        ids = table._select_ids(where)
        count = 0
        for rid in ids:
            count += table.update_row_by_id(rid, updates)
        return count

    def deleteRow(self, table_name: str, where: Dict[str, str]) -> int:
        table = self._get_table(table_name)
        return table.delete_rows(where)

    def deleteRowsWhere(self, table_name: str, where: Dict[str, str]) -> int:
        table = self._get_table(table_name)
        return table.delete_rows(where)

    def select(self, table_name: str, where: Optional[Dict[str, str]] = None) -> List[Dict[str, str]]:
        table = self._get_table(table_name)
        ids = table._select_ids(where or {})
        return [table.rows[rid].copy() for rid in sorted(ids)]

    def _get_table(self, table_name: str) -> Table:
        if table_name not in self.tables:
            raise TableNotFoundError(f"Table '{table_name}' not found.")
        return self.tables[table_name]
