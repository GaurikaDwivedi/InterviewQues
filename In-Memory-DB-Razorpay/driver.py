from inmemoryDB.datastore import DataStore

def driver():
    ds = DataStore()

    print("\n--- Creating 'users' table ---")
    ds.createTable("users", ["name", "email"])

    print("\n--- Inserting rows ---")
    id1 = ds.insertRow("users", ["Alice", "alice@mail.com"])
    id2 = ds.insertRow("users", ["Bob", "bob@mail.com"])
    id3 = ds.insertRow("users", ["Charlie", "charlie@mail.com"])
    print(f"Inserted rows with IDs: {id1}, {id2}, {id3}")

    print("\n--- Selecting all rows ---")
    print(ds.select("users"))

    print("\n--- Creating index on 'email' ---")
    ds.createIndex("users", "email")

    print("\n--- Updating row with id=2 ---")
    ds.updateRow("users", {"id": str(id2), "name": "Bobby"})
    print(ds.select("users"))

    print("\n--- Bulk update using updateRowsWhere ---")
    updated_count = ds.updateRowsWhere("users", {"email": "alice@mail.com"}, {"name": "Alicia"})
    print(f"Rows updated: {updated_count}")
    print(ds.select("users"))

    print("\n--- Bulk delete using deleteRowsWhere (delete all Bobbys) ---")
    deleted_count = ds.deleteRowsWhere("users", {"name": "Bobby"})
    print(f"Rows deleted: {deleted_count}")
    print(ds.select("users"))

    print("\n--- Deleting the 'users' table ---")
    ds.deleteTable("users")
    print("Table deleted successfully")

if __name__ == "__main__":
    driver()
