# main.py
# =========================================================
# POLYSCOPE PIPELINE — PARSER TEST / ENTRY POINT
# =========================================================

print("MAIN FILE EXECUTED")

# =========================================================
# IMPORTS
# =========================================================
from config import DATA_PATHS

from parsers.uid_parser        import parse_uid_map
from parsers.process_parser    import (parse_process_list,
                                       parse_process_status,
                                       parse_process_capabilities)
from parsers.system_parser     import parse_system_properties
from parsers.permission_parser import parse_permissions
from parsers.mac_parser        import parse_sepolicy
from parsers.dac_parser        import parse_all_dac
from parsers.binder_parser     import parse_binder_transactions
from parsers.service_parser    import parse_services


# =========================================================
# MAIN
# =========================================================
def main():

    print("\n========== PARSER TEST MODE ==========\n")

    # -------------------------
    # UID
    # -------------------------
    uid_data = parse_uid_map(DATA_PATHS["uid_map"],
                             DATA_PATHS["packages"])
    print(f"UIDs mapped:    {len(uid_data.get('uid_to_packages', {}))}")
    print(f"Packages found: {len(uid_data.get('package_to_uid', {}))}")

    # -------------------------
    # PROCESS
    # -------------------------
    process_list  = parse_process_list(DATA_PATHS["process_list"])
    process_status = parse_process_status(DATA_PATHS["process_status"])
    process_caps  = parse_process_capabilities(DATA_PATHS["process_capabilities"])

    print(f"Processes (list):   {len(process_list)}")
    print(f"Processes (status): {len(process_status)}")
    print(f"Capabilities:       {len(process_caps)}")

    # -------------------------
    # SYSTEM PROPERTIES
    # -------------------------
    system_data = parse_system_properties(DATA_PATHS["system_properties"])
    # system_data = {"properties": {...}, "services": {...}}
    print(f"System properties: {len(system_data.get('properties', {}))}")
    print(f"System services:   {len(system_data.get('services', {}))}")

    # -------------------------
    # PERMISSIONS
    # Each entry in the list is a directory of XML files.
    # -------------------------
    permission_data = parse_permissions([
        DATA_PATHS["permissions_system"],
        DATA_PATHS["permissions_vendor"],
        DATA_PATHS["permissions_product"],
    ])
    print(f"Permission apps:        {len(permission_data.get('apps', {}))}")
    print(f"Permission entries:     {len(permission_data.get('permissions', set()))}")

    # -------------------------
    # MAC (SEAndroid)
    # -------------------------
    mac_rules = parse_sepolicy(DATA_PATHS["mac_expanded"])
    print(f"MAC allow rules: {len(mac_rules)}")

    # -------------------------
    # DAC (filesystem dump)
    # -------------------------
    dac_objects = parse_all_dac(
        DATA_PATHS["dac_vendor"],
        DATA_PATHS["dac_system"],
        DATA_PATHS["dac_product"],
    )
    print(f"DAC objects: {len(dac_objects)}")

    # -------------------------
    # BINDER IPC
    # -------------------------
    binder_edges = parse_binder_transactions(DATA_PATHS["binder_txn"])
    print(f"Binder IPC edges: {len(binder_edges)}")

    # -------------------------
    # SERVICES
    # -------------------------
    services = parse_services(DATA_PATHS["activity_services"])
    print(f"Services: {len(services)}")

    print("\n========== PARSER TEST COMPLETE ==========\n")


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":
    main()