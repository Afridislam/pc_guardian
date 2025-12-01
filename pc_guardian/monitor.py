import psutil

def get_cpu_usage():
    return psutil.cpu_percent(interval=0.0)

def get_ram_usage():
    mem = psutil.virtual_memory()
    return mem.percent

def get_disk_usage():
    disk = psutil.disk_usage('/')
    return disk.percent
