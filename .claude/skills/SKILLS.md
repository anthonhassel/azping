# Technical Skills Required for azping Development

## Overview
This document outlines the technical skills, knowledge areas, and expertise required to successfully develop and maintain the azping network diagnostic tool for Azure.

---

## 1. Core Programming Skills

### 1.1 Python Proficiency (Required)
**Level:** Intermediate to Advanced

**Required Knowledge:**
- Python 3.9+ features and syntax
- Object-oriented programming (OOP) patterns
- Async/await for concurrent operations
- Exception handling and error management
- Type hints and type checking (mypy)
- Python packaging and distribution (pip, setuptools)

**Key Libraries:**
- `click` or `typer` - CLI framework
- `asyncio` - Asynchronous programming
- `requests` - HTTP client
- `pytest` - Unit testing
- `rich` - Terminal formatting

**Example Use Cases:**
```python
# Async API calls for performance
async def get_network_info(vm_id: str, subscription_id: str) -> NetworkInfo:
    async with NetworkClient(subscription_id) as client:
        return await client.get_vm_network_details(vm_id)

# CLI command definition with click
@click.command()
@click.option('--source-vm', required=True)
@click.option('--dest-ip', required=True)
def path(source_vm: str, dest_ip: str):
    """Show complete traffic path"""
    pass
```

---

## 2. Azure Platform Expertise

### 2.1 Azure Networking (Critical)
**Level:** Advanced

**Required Knowledge:**
- **Virtual Networks (VNets):** Subnets, address spaces, CIDR notation
- **VNet Peering:** Hub-and-spoke topologies, peering configurations, gateway transit
- **Network Security Groups (NSGs):** Rule priorities, inbound/outbound rules, service tags
- **Route Tables (UDRs):** User-defined routes, next-hop types, route propagation
- **Azure Firewall:** Rule processing, network/application rules, DNAT rules
- **VPN Gateway:** Site-to-site, point-to-site, BGP routing
- **ExpressRoute:** Private peering, Microsoft peering, circuit configurations
- **Private Endpoints:** Private Link, DNS configuration
- **NAT Gateway:** Outbound connectivity, SNAT exhaustion
- **Load Balancers:** Backend pools, health probes, load balancing rules
- **Application Gateway:** Backend health, path-based routing

**Practical Skills:**
- Design hub-and-spoke network topologies
- Troubleshoot spoke-to-spoke connectivity issues
- Analyze NSG effective rules and conflicts
- Understand route table precedence and next-hop resolution
- Diagnose hybrid connectivity (VPN/ExpressRoute)

### 2.2 Azure Network Watcher (Critical)
**Level:** Intermediate to Advanced

**Required Knowledge:**
- Network Watcher capabilities and APIs
- Next Hop analysis
- IP Flow Verify
- Connectivity Check
- Effective security rules
- Effective route tables
- Regional availability requirements

**API Operations:**
```python
# Example Network Watcher operations
network_watcher.get_next_hop(vm_id, source_ip, dest_ip)
network_watcher.verify_ip_flow(vm_id, direction, protocol, local_port, remote_port, local_ip, remote_ip)
network_watcher.check_connectivity(source_vm, dest_vm, dest_port)
```

### 2.3 Azure SDK for Python (Required)
**Level:** Intermediate

**Key SDKs:**
- `azure-identity` - Authentication and credential management
- `azure-mgmt-network` - Network resource management
- `azure-mgmt-compute` - Virtual machine information
- `azure-mgmt-resource` - Resource group and subscription queries
- `azure-core` - Core Azure SDK features (retries, logging)

**Authentication Patterns:**
```python
from azure.identity import DefaultAzureCredential, ManagedIdentityCredential
from azure.mgmt.network import NetworkManagementClient

# Local development (Azure CLI)
credential = DefaultAzureCredential()

# Azure Functions/VM (Managed Identity)
credential = ManagedIdentityCredential()

# Initialize clients
network_client = NetworkManagementClient(credential, subscription_id)
```

### 2.4 Azure Resource Manager (ARM) (Required)
**Level:** Intermediate

**Required Knowledge:**
- Resource IDs and ARM resource hierarchy
- Subscription, resource group, resource structure
- Resource naming conventions
- Cross-subscription resource references
- ARM REST API basics

---

## 3. Network Fundamentals

### 3.1 TCP/IP Networking (Required)
**Level:** Intermediate to Advanced

**Required Knowledge:**
- IP addressing and subnetting (IPv4/IPv6)
- CIDR notation and subnet calculations
- TCP/UDP protocols and port numbers
- ICMP protocol and ping/traceroute
- NAT and SNAT concepts
- Routing basics (static routes, default gateway)
- DNS resolution and name resolution

**Practical Skills:**
- Calculate subnet ranges and determine IP membership
- Understand packet flow through network layers
- Diagnose port connectivity issues
- Interpret routing tables

### 3.2 Network Troubleshooting (Required)
**Level:** Intermediate

**Tools & Concepts:**
- ping, traceroute, telnet, netcat
- Port scanning and reachability testing
- Network path analysis
- Latency and packet loss measurement
- Firewall rule evaluation logic

---

## 4. Development & DevOps Skills

### 4.1 CLI Development (Required)
**Level:** Intermediate

**Skills:**
- Command-line argument parsing
- Interactive prompts and user input
- Terminal output formatting (colors, tables)
- Progress indicators and spinners
- Error message design
- Help text and documentation

**Libraries:**
- `click` / `typer` - CLI frameworks
- `rich` - Terminal formatting
- `tabulate` - Table rendering

### 4.2 Testing (Required)
**Level:** Intermediate

**Skills:**
- Unit testing with pytest
- Mocking Azure SDK calls
- Test fixtures and parametrized tests
- Integration testing strategies
- Test coverage measurement

**Example:**
```python
# Mock Azure API responses
@pytest.fixture
def mock_network_client(mocker):
    client = mocker.Mock()
    client.network_interfaces.get.return_value = create_mock_nic()
    return client

def test_get_vm_network_info(mock_network_client):
    result = get_vm_info('test-vm', mock_network_client)
    assert result.private_ip == '10.0.1.4'
```

### 4.3 Python Packaging (Required)
**Level:** Intermediate

**Skills:**
- `setup.py` / `pyproject.toml` configuration
- PyPI package publishing
- Dependency management
- Version management (semantic versioning)
- Entry points and console scripts

### 4.4 Git & Version Control (Required)
**Level:** Intermediate

**Skills:**
- Git workflows (feature branches, pull requests)
- Commit message conventions
- Code review practices
- GitHub Actions for CI/CD

---

## 5. Azure Deployment & Operations

### 5.1 Azure Functions (Optional - Phase 2)
**Level:** Beginner to Intermediate

**Skills:**
- Python Azure Functions development
- HTTP triggers and bindings
- Managed Identity configuration
- Function App deployment
- Consumption vs. Premium plans

### 5.2 Azure Virtual Machines (Optional)
**Level:** Beginner

**Skills:**
- VM deployment and configuration
- System-wide package installation (Linux/Windows)
- Managed Identity assignment
- Custom script extensions

### 5.3 Authentication & RBAC (Required)
**Level:** Intermediate

**Skills:**
- Azure Active Directory authentication flows
- Managed Identity (System vs. User Assigned)
- Azure RBAC roles and permissions
- Service principal creation and usage
- `DefaultAzureCredential` chain

**Required Roles Understanding:**
- Reader
- Network Contributor
- Custom role creation (if needed)

---

## 6. Documentation & Communication

### 6.1 Technical Writing (Required)
**Level:** Intermediate

**Skills:**
- CLI usage documentation
- API documentation
- Troubleshooting guides
- README and contribution guides
- Code comments and docstrings

### 6.2 User Experience Design (Optional)
**Level:** Beginner

**Skills:**
- Command naming conventions
- Error message clarity
- Progressive disclosure (simple to advanced)
- Sensible defaults

---

## 7. Recommended Learning Path

### Phase 1: Foundation (2-4 weeks)
1. **Python Fundamentals**
   - Python 3.9+ features
   - Async programming with asyncio
   - CLI development with click/typer

2. **Azure Basics**
   - Azure subscription and resource groups
   - Azure CLI usage
   - Azure portal navigation

3. **Azure Networking Basics**
   - VNets, subnets, NSGs
   - Basic network topology concepts

### Phase 2: Core Skills (4-6 weeks)
1. **Azure SDK for Python**
   - Authentication with azure-identity
   - Network management APIs
   - Error handling and retries

2. **Azure Network Watcher**
   - API documentation and examples
   - Next Hop, IP Flow Verify operations
   - Effective rules and routes

3. **Advanced Networking**
   - Hub-and-spoke topologies
   - VNet peering configurations
   - Route table precedence

### Phase 3: Advanced Topics (2-4 weeks)
1. **Hybrid Connectivity**
   - VPN Gateway configurations
   - ExpressRoute basics
   - BGP and route propagation

2. **Testing & Quality**
   - Unit testing with pytest
   - Mocking Azure APIs
   - CI/CD with GitHub Actions

3. **Deployment Models**
   - Azure Functions development
   - Package distribution

---

## 8. Skill Assessment Checklist

Use this checklist to assess readiness:

### Core Programming
- [ ] Can write Python 3.9+ with type hints
- [ ] Comfortable with async/await patterns
- [ ] Can build CLI tools with click/typer
- [ ] Experience with pytest for testing
- [ ] Can package Python applications for distribution

### Azure Networking
- [ ] Understand VNet, subnet, and NSG concepts
- [ ] Can troubleshoot spoke-to-spoke connectivity
- [ ] Know how to read NSG rules and priorities
- [ ] Understand route tables and next-hop types
- [ ] Familiar with private endpoints and service endpoints

### Azure SDK
- [ ] Can authenticate using DefaultAzureCredential
- [ ] Can query VM network information via SDK
- [ ] Can retrieve NSG effective rules
- [ ] Can work with Network Watcher APIs
- [ ] Understand Azure resource ID structure

### Development
- [ ] Can write unit tests with mocks
- [ ] Familiar with Git workflows
- [ ] Can format terminal output with colors/tables
- [ ] Know how to handle errors gracefully
- [ ] Can write clear documentation

---

## 9. Team Composition (Recommended)

### Minimum Team
**1-2 Developers** with:
- Strong Python skills
- Azure networking knowledge
- Azure SDK experience

### Ideal Team
- **Lead Developer** (Azure + Python expert)
- **Network Specialist** (Azure networking SME)
- **DevOps Engineer** (Deployment and packaging)
- **Technical Writer** (Documentation)

---

## 10. External Resources

### Learning Resources
1. **Azure Networking:**
   - [Microsoft Learn: Azure Networking](https://learn.microsoft.com/en-us/training/paths/azure-network-fundamentals/)
   - [Azure Network Watcher Documentation](https://learn.microsoft.com/en-us/azure/network-watcher/)

2. **Python Development:**
   - [Real Python: CLI Applications](https://realpython.com/command-line-interfaces-python-argparse/)
   - [Click Documentation](https://click.palletsprojects.com/)
   - [Rich Library](https://rich.readthedocs.io/)

3. **Azure SDK:**
   - [Azure SDK for Python](https://learn.microsoft.com/en-us/python/api/overview/azure/)
   - [Azure Identity Examples](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme)

### Community Resources
- Azure SDK for Python GitHub: https://github.com/Azure/azure-sdk-for-python
- Stack Overflow: `azure` + `azure-network-watcher` tags
- Azure Tech Community forums

---

## 11. Success Criteria

A developer is ready to contribute when they can:

1. **Query Azure resources** using the Python SDK with proper authentication
2. **Retrieve NSG effective rules** for a VM and interpret the output
3. **Use Network Watcher APIs** to perform next-hop analysis
4. **Build a simple CLI tool** that accepts arguments and formats output
5. **Write unit tests** that mock Azure SDK calls
6. **Troubleshoot basic Azure networking issues** (NSG rules, routing)

---

## 12. Knowledge Gaps & Mitigation

| Gap | Impact | Mitigation |
|-----|--------|------------|
| Limited Azure networking experience | High | Pair programming with network specialist, focused learning modules |
| No async Python experience | Medium | Study asyncio patterns, start with simpler sync implementation first |
| Unfamiliar with Azure SDK | Medium | SDK documentation review, example code study |
| Limited CLI development experience | Low | Use well-documented frameworks (click/typer), follow examples |

---

## Document Control

**Version:** 1.0
**Last Updated:** 2026-01-18
**Owner:** Development Team
**Status:** Draft
