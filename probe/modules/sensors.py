import psutil

from probe.module import Module

class Sensors(Module):
    def __init__(self):
        """
        Hardware temperature and fan sensors, beyond just CPU core temp
        """
        self.name = "sensors"
        self.description = "Hardware temperature and fan sensors"

    def get_data(self):
        data = {}

        data.update(self._get_temperatures())
        data.update(self._get_fans())

        return data

    def _get_temperatures(self):
        try:
            temperatures = psutil.sensors_temperatures()
        except AttributeError:
            temperatures = {}

        readings = []
        for chip, entries in temperatures.items():
            for entry in entries:
                readings.append({
                    "chip": chip,
                    "label": entry.label or chip,
                    "current_c": entry.current,
                    "high_c": entry.high,
                    "critical_c": entry.critical,
                })

        return {"temperatures": readings}

    def _get_fans(self):
        try:
            fans = psutil.sensors_fans()
        except AttributeError:
            fans = {}

        readings = []
        for chip, entries in fans.items():
            for entry in entries:
                readings.append({
                    "chip": chip,
                    "label": entry.label or chip,
                    "speed_rpm": entry.current,
                })

        return {"fans": readings}
