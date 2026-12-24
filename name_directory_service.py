class NameService:
    def __init__(self):
        self.name_mapping = {}

    def register_name(self, resource_name, resource_location):
        self.name_mapping[resource_name] = resource_location
        print(f"Resource '{resource_name}' registered at '{resource_location}'")

    def resolve_name(self, resource_name):
        return self.name_mapping.get(resource_name, "Resource not found")

    def update_location(self, resource_name, new_location):
        if resource_name in self.name_mapping:
            self.name_mapping[resource_name] = new_location
            print(f"Resource '{resource_name}' updated to new location: '{new_location}'")
        else:
            print(f"Resource '{resource_name}' not found")


class DirectoryService:
    def __init__(self):
        self.directory = {}

    def register_object(self, object_name, attributes):
        self.directory[object_name] = attributes
        print(f"Object '{object_name}' registered with attributes: {attributes}")

    def search_object(self, object_name):
        result = self.directory.get(object_name)
        if result:
            return f"{object_name} -> {result}"
        return f"{object_name} -> Object not found"

    def update_attributes(self, object_name, new_attributes):
        if object_name in self.directory:
            self.directory[object_name].update(new_attributes)
            print(f"Object '{object_name}' updated: {self.directory[object_name]}")
        else:
            print(f"Object '{object_name}' not found")


# =========================
# Pengujian (Implementation)
# =========================
if __name__ == "__main__":
    print("=== 1. NAME SERVICE ===")
    ns = NameService()
    
    # Registrasi data wajib
    ns.register_name("example.com", "192.168.1.1")
    ns.register_name("lab-server", "10.0.0.5")
    ns.register_name("backup-storage", "/mnt/backup-01")
    
    print("\n--- Hasil Pencarian Awal (Name Service) ---")
    print("example.com     ->", ns.resolve_name("example.com"))
    print("lab-server      ->", ns.resolve_name("lab-server"))
    print("backup-storage  ->", ns.resolve_name("backup-storage"))
    print("unknown-host    ->", ns.resolve_name("unknown-host"))  # Penanganan tidak ditemukan

    print("\n--- Pembaruan Dinamis (Name Service) ---")
    ns.update_location("lab-server", "10.0.0.99")
    print("lab-server (baru) ->", ns.resolve_name("lab-server"))

    print("\n=== 2. DIRECTORY SERVICE ===")
    ds = DirectoryService()
    
    # Registrasi data wajib
    ds.register_object("john_doe", {
        "email": "john@example.com",
        "role": "admin"
    })
    ds.register_object("alice_smith", {
        "email": "alice@company.com",
        "role": "staff"
    })
    
    print("\n--- Hasil Pencarian Awal (Directory Service) ---")
    print(ds.search_object("john_doe"))
    print(ds.search_object("alice_smith"))
    print(ds.search_object("unknown_user"))  # Penanganan tidak ditemukan

    print("\n--- Pembaruan Dinamis (Directory Service) ---")
    # Mengubah role alice_smith secara dinamis
    ds.update_attributes("alice_smith", {"role": "manager", "status": "active"})
    print(ds.search_object("alice_smith"))