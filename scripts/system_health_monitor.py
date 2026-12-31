
import shutil
import subprocess
import platform
from datetime import datetime


def get_cpu_usage():
    try:
        if platform.system() == "Linux":
            result = subprocess.run(
                ["top", "-bn1"],
                capture_output=True,
                text=True
            )
            for line in result.stdout.splitlines():
                if "Cpu(s)" in line or "%Cpu(s)" in line:
                    idle = float(line.split("id")[0].split()[-1])
                    return round(100 - idle, 2)
        return None
    except Exception:
        return None


def get_memory_usage():
    try:
        if platform.system() == "Linux":
            with open("/proc/meminfo", "r") as file:
                info = {}
                for line in file:
                    key, value = line.split(":", 1)
                    info[key] = int(value.strip().split()[0])

            total = info["MemTotal"]
            available = info["MemAvailable"]
            used = total - available

            return round((used / total) * 100, 2)
    except Exception:
        return None


def get_disk_usage():
    usage = shutil.disk_usage("/")
    return round((usage.used / usage.total) * 100, 2)


def main():
    print("\n===== SYSTEM HEALTH REPORT =====")
    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    cpu = get_cpu_usage()
    memory = get_memory_usage()
    disk = get_disk_usage()

    print(f"CPU Usage: {cpu if cpu is not None else 'Unavailable'}%")
    print(f"Memory Usage: {memory if memory is not None else 'Unavailable'}%")
    print(f"Disk Usage: {disk}%")

    print("\n===== HEALTH ALERTS =====")

    if cpu is not None and cpu > 80:
        print("WARNING: High CPU usage!")

    if memory is not None and memory > 80:
        print("WARNING: High memory usage!")

    if disk > 80:
        print("WARNING: High disk usage!")

    if (
        (cpu is None or cpu <= 80)
        and (memory is None or memory <= 80)
        and disk <= 80
    ):
        print("System health is normal.")

    print("==============================\n")


if __name__ == "__main__":
    main()
