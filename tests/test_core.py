from dns_hunter.core import subdomain_entropy

def test_high_entropy_subdomain():
    assert subdomain_entropy("a9f8d7c6b5e4f3a2b1c0") > 3.5
