"""IP network membership. Run with Python 3; assertions verify the example."""

from ipaddress import ip_address, ip_network
network = ip_network('192.0.2.0/24')
assert ip_address('192.0.2.42') in network
assert ip_address('192.0.3.42') not in network
assert network.num_addresses == 256
print('OK: ip_network')
