import psutil

from probe.module import Module

class Network(Module):
    def __init__(self):
        """
        Network stats (bytes sent/received, packets, errors)
        """
        self.name = "network"
        self.description = "Network stats"

    def get_data(self):
        """
        Return dictionary with all network information
        """
        data = {}

        data.update(self._get_io_counters())
        data.update(self._get_interfaces())
        data.update(self._get_connections())

        return data

    def _get_io_counters(self):
        """
        Get cumulative network I/O counters
        """
        counters = psutil.net_io_counters()

        return {
            "bytes_sent": counters.bytes_sent,
            "bytes_recv": counters.bytes_recv,
            "packets_sent": counters.packets_sent,
            "packets_recv": counters.packets_recv,
            "errin": counters.errin,
            "errout": counters.errout,
            "dropin": counters.dropin,
            "dropout": counters.dropout,
        }

    def _get_interfaces(self):
        """
        Get list of network interface names
        """
        return {"interfaces": list(psutil.net_if_addrs().keys())}

    def _get_connections(self):
        """
        Listening ports and established connection count. Falls back to an
        empty/unknown result if the process lacks permission to see other
        users' sockets, rather than raising.
        """
        try:
            connections = psutil.net_connections(kind="inet")
        except (psutil.AccessDenied, PermissionError):
            return {"listening_ports": [], "established_connections": None}

        listening_ports = sorted({
            connection.laddr.port
            for connection in connections
            if connection.status == psutil.CONN_LISTEN and connection.laddr
        })

        established_connections = sum(
            1 for connection in connections if connection.status == psutil.CONN_ESTABLISHED
        )

        return {
            "listening_ports": listening_ports,
            "established_connections": established_connections,
        }

