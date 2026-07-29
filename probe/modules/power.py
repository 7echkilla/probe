import psutil

from probe.module import Module

class Power(Module):
    def __init__(self):
        """
        Battery and power status - reports absent gracefully on
        desktops/servers with no battery
        """
        self.name = "power"
        self.description = "Battery and power status"

    def get_data(self):
        battery = psutil.sensors_battery()

        if (battery is None):
            return {"battery_present": False, "percent": None, "plugged_in": None, "seconds_left": None}

        seconds_left = battery.secsleft
        if (seconds_left in (psutil.POWER_TIME_UNLIMITED, psutil.POWER_TIME_UNKNOWN)):
            seconds_left = None

        return {
            "battery_present": True,
            "percent": round(battery.percent, 1),
            "plugged_in": battery.power_plugged,
            "seconds_left": seconds_left,
        }
