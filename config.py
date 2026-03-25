# config.py
# =========================================================
# POLYSCOPE PIPELINE CONFIGURATION
# =========================================================

import os

# =========================================================
# BASE DIRECTORY
# Resolves to the directory where this config.py lives,
# so all relative paths work regardless of where you
# invoke python from.
# =========================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")


def data(filename):
    """Return absolute path to a file inside data/"""
    return os.path.join(DATA_DIR, filename)


# =========================================================
# DATA FILE PATHS
# =========================================================
DATA_PATHS = {
    # --- Binder IPC ---
    # binder_txn can be a single file OR a directory of
    # per-transaction files; binder_parser handles both.
    "binder_txn":       data("binder_txn.txt"),
    "binder_stats":     data("binder_stats.txt"),
    "binder_services":  data("binder_services.txt"),
    "binder_state":     data("binder_state.txt"),

    # --- Process info ---
    "process_list":         data("process_list.txt"),
    "process_status":       data("process_status.txt"),
    "process_capabilities": data("process_capabilities.txt"),

    # --- UID / Package map ---
    "uid_map":   data("uid_map.txt"),
    "packages":  data("packages.txt"),

    # --- DAC filesystem dumps ---
    "dac_system":   data("dac_system.txt"),
    "dac_vendor":   data("dac_vendor.txt"),
    "dac_product":  data("dac_product.txt"),
    # convenience alias that covers all three
    "dac_data":     data("dac_data.txt"),

    # --- MAC / SEAndroid policy ---
    "mac_expanded": data("mac_expanded.txt"),

    # --- Android permissions (directories) ---
    "permissions_system":  data("permissions_system"),
    "permissions_vendor":  data("permissions_vendor"),
    "permissions_product": data("permissions_product"),

    # --- Services ---
    "activity_services": data("activity_services.txt"),

    # --- System properties ---
    "system_properties": data("system_properties.txt"),
    "system_dumpsys":    data("system_dumpsys.txt"),

    # --- Mount info (for fs-writable / symlink checks) ---
    "mounts": data("mounts.txt"),
}

# =========================================================
# OUTPUT DIRECTORY
# =========================================================
OUTPUT_DIR = os.path.join(BASE_DIR, "output")