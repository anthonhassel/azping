# Product Requirements Document: azping

## 1. Overview

**Product Name:** azping  
**Version:** 1.0  
**Author:** Cloud Architecture Team  
**Date:** January 2026  
**Status:** Draft

### 1.1 Executive Summary
azping is a command-line network diagnostic tool designed for Azure cloud architects to quickly troubleshoot connectivity issues across Azure virtual networks, hybrid connections, and internet-bound traffic. The tool provides network-layer visibility into traffic paths, next hops, NSG rules, and port accessibility.

### 1.2 Problem Statement
Azure cloud architects spend significant time troubleshooting network connectivity issues across:
- VNet peerings
- Spoke-to-spoke communication in hub-and-spoke topologies
- Traffic to on-premises networks
- Internet-bound traffic
- NSG rule conflicts and effective security rules

Current Azure tools (Network Watcher, portal UI, PowerShell) are fragmented and require multiple steps to diagnose simple connectivity issues.

### 1.3 Goals
- Provide quick, command-line based network diagnostics
- Show clear traffic paths and next hop information
- Display port accessibility (open/closed status)
- Support both ad-hoc queries and interactive testing
- Work from local workstations, Azure Functions, and Azure VMs
- Maintain read-only operations (no configuration changes)

---

## 2. Target Users

**Primary:** Azure Cloud Architects and Network Engineers  
**Secondary:** DevOps Engineers, Platform Teams

**User Personas:**
- Cloud Architect troubleshooting spoke-to-spoke connectivity
- Network Engineer validating NSG rules before deployment
- DevOps Engineer diagnosing service connectivity issues
- Platform Team member investigating on-prem connectivity

---

## 3. Functional Requirements

### 3.1 Core Features

#### F1: Next Hop Analysis
**Priority:** P0 (Must Have)

Show the next hop for traffic from a source to destination, including:
- Next hop type (VirtualNetworkGateway, VNetPeering, Internet, VirtualAppliance, None)
- Next hop IP address
- Route table information
- Effective routes at the source

**Example Command:**
```bash
azping nexthop --source 10.0.1.4 --dest 10.1.2.5
azping nexthop --source-vm myvm --dest-ip 8.8.8.8
```

**Output:** Table showing hop-by-hop path with route source and next hop details

---

#### F2: Traffic Path Visualization
**Priority:** P0 (Must Have)

Display the complete traffic path from source to destination, including:
- All hops in the path
- VNet peering connections traversed
- Network Virtual Appliances (NVAs) in the path
- VPN/ExpressRoute gateways

**Example Command:**
```bash
azping path --source 10.0.1.4 --dest 192.168.1.10
azping path --source-vm spoke1-vm --dest-vm spoke2-vm
```

**Output:** ASCII diagram or table showing complete path with VNet names and peering info

---

#### F3: NSG Rule Analysis
**Priority:** P0 (Must Have)

Show effective NSG rules for a given connection:
- Inbound rules at destination
- Outbound rules at source
- Allow/Deny verdict
- Priority order
- Rule name and source (NSG name)

**Example Command:**
```bash
azping nsg --source 10.0.1.4 --dest 10.1.2.5 --port 443
azping nsg --source-vm myvm --dest-ip 8.8.8.8 --protocol tcp --port 80
```

**Output:** Table showing effective rules, verdict (ALLOW/DENY), and why

---

#### F4: Port Connectivity Test
**Priority:** P0 (Must Have)

Test actual connectivity to a destination port:
- TCP port reachability
- ICMP ping (if allowed)
- Connection latency
- Packet loss (for continuous ping mode)

**Example Command:**
```bash
azping test --source-vm myvm --dest-ip 10.1.2.5 --port 443
azping test --source 10.0.1.4 --dest google.com --port 80
azping ping --source-vm myvm --dest-ip 10.1.2.5 --count 10
```

**Output:** Connection status, latency, packet loss statistics

---

#### F5: Multi-Protocol Support
**Priority:** P1 (Should Have)

Support common protocols:
- TCP (default)
- UDP
- ICMP
- Common application ports (HTTP/80, HTTPS/443, RDP/3389, SSH/22, etc.)

**Example Command:**
```bash
azping test --source-vm myvm --dest-ip 10.1.2.5 --protocol udp --port 53
```

---

#### F6: Spoke-to-Spoke Diagnostics
**Priority:** P0 (Must Have)

Specialized mode for hub-and-spoke topology troubleshooting:
- Identify hub VNet
- Check peering status
- Verify UDR (User Defined Routes) for spoke-to-spoke traffic
- Validate gateway transit settings

**Example Command:**
```bash
azping spoke-to-spoke --source-vnet spoke1 --dest-vnet spoke2
azping hub-check --hub-vnet hub-vnet --spoke-vnet spoke1
```

**Output:** Table showing peering status, gateway transit, UDR conflicts

---

#### F7: On-Premises Connectivity Check
**Priority:** P1 (Should Have)

Diagnose connectivity to on-premises networks:
- VPN Gateway status
- ExpressRoute circuit status
- BGP route advertisements
- Connection health

**Example Command:**
```bash
azping onprem --source-vm azurevm --dest-ip 192.168.1.10
azping gateway-status --vnet myvnet
```

**Output:** Gateway health, connection status, route propagation info

---

#### F8: Internet Connectivity Check
**Priority:** P1 (Should Have)

Test and analyze internet-bound traffic:
- Public IP resolution
- NAT Gateway status
- Outbound connectivity
- Public IP SNAT exhaustion indicators

**Example Command:**
```bash
azping internet --source-vm myvm --dest-url google.com
azping public-ip --vm myvm
```

**Output:** Outbound path, public IP used, connectivity status

---

#### F9: Diagnostic Mode (Health Check)
**Priority:** P0 (Must Have)

Comprehensive diagnostic check that gathers all essential network information for a VM or subnet before troubleshooting. This is the "first command to run" when investigating issues.

**Information Gathered:**
- **VM/NIC Details:** Private IP(s), public IP, accelerated networking status
- **VNet Information:** VNet name, address space, subnet, DNS servers
- **Open Ports:** All inbound/outbound ports currently allowed by NSG rules
- **Effective Routes:** Complete routing table with next hops
- **Peering Status:** All VNet peerings and their state (connected/disconnected)
- **Gateway Information:** VPN/ExpressRoute gateway status if present
- **DNS Configuration:** DNS servers, custom DNS settings
- **Network Watcher Status:** Availability in the region
- **Common Port Status:** Pre-check common ports (22, 80, 443, 3389, 1433, etc.)

**Example Command:**
```bash
azping check --vm myvm
azping check --vm myvm --detailed
azping check --subnet mysubnet
azping check --vnet myvnet
```

**Output Sections:**
1. **Overview Table:** VM name, resource group, location, status
2. **Network Configuration:** IP addresses, VNet, subnet, DNS
3. **Open Ports Table:** 
   - Inbound: Source, Port, Protocol, Priority, Action
   - Outbound: Destination, Port, Protocol, Priority, Action
4. **Routing Table:** Destination, Next Hop Type, Next Hop IP, Route Source
5. **Peering Status:** Peer VNet, Status, Gateway Transit, Allow Forwarded Traffic
6. **Gateway Summary:** Type, Status, Connection State
7. **Health Summary:** Green/Yellow/Red indicators for common issues

**Quick Health Indicators:**
- ✅ Green: No issues detected
- ⚠️ Yellow: Potential issues (e.g., deny-all NSG rules, no peering)
- ❌ Red: Critical issues (e.g., VM stopped, NIC detached, peering failed)

**Detailed Mode (`--detailed`):**
- Full NSG rule lists (not just effective rules)
- All subnet configurations in the VNet
- Service endpoints enabled
- Private endpoints configured
- Application Security Groups (ASGs)

**Export Option:**
```bash
azping check --vm myvm --export report.json
azping check --vm myvm --export report.txt
```

This provides a complete baseline snapshot for documentation or sharing with team members.

---

### 3.2 Output & Display

#### F10: Human-Readable Tables
**Priority:** P0 (Must Have)

All output formatted as clean, readable tables:
- Column-aligned text tables
- Color coding (green=allow/success, red=deny/failure, yellow=warning)
- Clear headers and separators
- Summary sections

**Library:** Use Python Rich library for beautiful terminal output

---

#### F11: Speed & Simplicity
**Priority:** P0 (Must Have)

- Commands return results in < 5 seconds for simple queries
- Minimal required parameters (smart defaults)
- Clear error messages
- No unnecessary verbosity

---

### 3.3 Input Methods

#### F12: Flexible Resource Specification
**Priority:** P0 (Must Have)

Support multiple ways to specify sources and destinations:
- IP addresses: `--source-ip 10.0.1.4`
- VM names: `--source-vm myvm`
- Subnet references: `--source-subnet mysubnet`
- Resource IDs: `--source-id /subscriptions/.../virtualMachines/myvm`
- FQDNs: `--dest google.com`

---

#### F13: Smart Defaults
**Priority:** P1 (Should Have)

- Auto-detect current subscription from Azure CLI context
- Default protocol: TCP
- Default port: 443 (HTTPS)
- Intelligent VM selection if multiple VMs have same name (prompt user)

---

### 3.4 Multi-Subscription Support

#### F14: Cross-Subscription Queries
**Priority:** P1 (Should Have)

Support resources across different subscriptions:
- Explicitly specify subscription: `--subscription <subscription-id>`
- Search across all accessible subscriptions: `--all-subscriptions`
- Source and destination in different subscriptions

**Example:**
```bash
azping path --source-vm vm1 --subscription sub1 --dest-vm vm2 --dest-subscription sub2
```

---

## 4. Non-Functional Requirements

### 4.1 Performance
- **Response Time:** < 5 seconds for simple queries, < 15 seconds for complex path analysis
- **Scalability:** Handle networks with 100+ VNets and 1000+ VMs
- **Concurrency:** Support parallel queries for batch diagnostics

### 4.2 Reliability
- **Error Handling:** Graceful failures with clear error messages
- **Retries:** Auto-retry transient Azure API failures (3 attempts)
- **Validation:** Validate inputs before making API calls

### 4.3 Security
- **Authentication:** Azure CLI credentials (`az login` session)
- **Read-Only:** No write operations to Azure resources
- **Credentials:** Support Managed Identity when deployed to Azure Functions/VMs
- **Least Privilege:** Require only Reader role on network resources

### 4.4 Usability
- **Documentation:** Built-in help for all commands (`azping --help`, `azping nexthop --help`)
- **Examples:** Include usage examples in help text
- **Intuitive:** Follow Azure CLI naming conventions and patterns

### 4.5 Portability
- **Local Workstation:** Windows, macOS, Linux
- **Azure Functions:** Python runtime (3.9+)
- **Azure VMs:** Ubuntu, Windows Server
- **Packaging:** Distributable as pip package and standalone binary

### 4.6 Maintainability
- **Code Quality:** Unit tests for core logic (>80% coverage)
- **Dependencies:** Minimal external dependencies
- **Logging:** Optional verbose mode for debugging (`--verbose`)

---

## 5. Technical Architecture

### 5.1 Technology Stack

**Language:** Python 3.9+

**Core Libraries:**
- `azure-identity` - Authentication
- `azure-mgmt-network` - Azure Network APIs
- `azure-mgmt-compute` - VM information
- `click` or `typer` - CLI framework
- `rich` - Terminal formatting and tables
- `requests` - HTTP connectivity tests

**Optional:**
- `asyncio` - Parallel API calls for performance
- `pytest` - Unit testing

### 5.2 Azure APIs Used

- **Network Watcher:** Next Hop, IP Flow Verify, Connectivity Check
- **Virtual Networks:** VNet details, peerings, subnets
- **Network Security Groups:** Effective security rules
- **Route Tables:** User-defined routes, effective routes
- **Virtual Network Gateways:** VPN/ExpressRoute status
- **Network Interfaces:** VM NIC details

### 5.3 Authentication Flow

**Local Execution:**
1. Use `DefaultAzureCredential` from `azure-identity`
2. Falls back to Azure CLI credentials (`az login`)
3. Prompts user to run `az login` if not authenticated

**Azure Functions / VM:**
1. Use Managed Identity (System or User Assigned)
2. No credentials required
3. Requires appropriate RBAC roles on network resources

### 5.4 Deployment Models

#### Model 1: Local CLI Tool
- Install via pip: `pip install azping`
- Run from terminal: `azping <command>`
- Uses local Azure CLI credentials

#### Model 2: Azure Functions
- Deploy as HTTP-triggered function
- Accept parameters via HTTP POST
- Return JSON results
- Use Managed Identity for authentication

#### Model 3: Azure VM
- Pre-installed on jump boxes / bastion hosts
- System-wide installation: `/usr/local/bin/azping`
- Use Managed Identity for authentication

---

## 6. Command Structure

### 6.1 Command Hierarchy

```
azping
├── check            # Diagnostic mode - get complete network info
├── nexthop          # Show next hop for traffic
├── path             # Show complete traffic path
├── nsg              # Analyze NSG rules
├── test             # Test port connectivity
├── ping             # ICMP ping test
├── spoke-to-spoke   # Spoke-to-spoke diagnostics
├── onprem           # On-premises connectivity
├── internet         # Internet connectivity
├── gateway-status   # VPN/ER gateway status
└── version          # Show version
```

### 6.2 Global Options

```
--subscription <id>      # Target subscription
--dest-subscription <id> # Destination subscription (if different)
--all-subscriptions      # Search all accessible subscriptions
--verbose                # Detailed logging
--output {table,json}    # Output format (default: table)
--no-color               # Disable colored output
--help                   # Show help
```

### 6.3 Common Parameters

**Source Specification:**
- `--source-ip <ip>`
- `--source-vm <name>`
- `--source-subnet <name>`
- `--source-nic <name>`
- `--source-id <resource-id>`

**Destination Specification:**
- `--dest-ip <ip>`
- `--dest-vm <name>`
- `--dest-url <fqdn>`
- `--dest-id <resource-id>`

**Protocol & Port:**
- `--protocol {tcp,udp,icmp}` (default: tcp)
- `--port <number>` (default: 443)

---

## 7. Example Usage Scenarios

### Scenario 0: First-Time Diagnostic Check
```bash
# Run complete diagnostic on a VM before troubleshooting
azping check --vm prod-web-vm

# Get detailed configuration including all NSG rules
azping check --vm prod-web-vm --detailed

# Export diagnostic report for documentation
azping check --vm prod-web-vm --export baseline-report.txt

# Check entire subnet health
azping check --subnet prod-subnet

# Quick health check of a VNet and all peerings
azping check --vnet hub-vnet
```

### Scenario 1: Troubleshoot Spoke-to-Spoke Connectivity
```bash
# Check if traffic can flow from VM in spoke1 to VM in spoke2
azping path --source-vm spoke1-vm --dest-vm spoke2-vm

# Check NSG rules for HTTPS traffic
azping nsg --source-vm spoke1-vm --dest-vm spoke2-vm --port 443

# Test actual connectivity
azping test --source-vm spoke1-vm --dest-vm spoke2-vm --port 443
```

### Scenario 2: Diagnose On-Premises Connectivity
```bash
# Check path to on-prem server
azping path --source-vm azure-vm --dest-ip 192.168.1.10

# Check VPN gateway status
azping gateway-status --vnet hub-vnet

# Test connectivity to on-prem SQL server
azping test --source-vm azure-vm --dest-ip 192.168.1.10 --port 1433
```

### Scenario 3: Validate Internet Access
```bash
# Check how VM reaches internet
azping internet --source-vm myvm --dest-url google.com

# Test outbound HTTPS
azping test --source-vm myvm --dest-url google.com --port 443

# See public IP used for outbound
azping public-ip --vm myvm
```

### Scenario 4: NSG Rule Validation
```bash
# Check if SSH is allowed
azping nsg --source-ip 203.0.113.5 --dest-vm prod-vm --port 22

# Check all effective rules for a VM
azping nsg --vm prod-vm --show-all
```

---

## 8. Success Metrics

### 8.1 Usage Metrics
- **Adoption:** 50+ active users within first 3 months
- **Frequency:** Average 10+ queries per user per week
- **Coverage:** Used for 80% of network troubleshooting tasks

### 8.2 Performance Metrics
- **Speed:** 95% of queries complete in < 5 seconds
- **Accuracy:** 99% match with manual Azure portal verification
- **Reliability:** < 1% error rate on valid queries

### 8.3 User Satisfaction
- **Time Saved:** Reduce troubleshooting time by 50% vs. portal/PowerShell
- **Ease of Use:** User can learn core commands in < 30 minutes
- **Feedback:** Positive feedback from 90% of users

---

## 9. Future Enhancements (Out of Scope for v1.0)

### Phase 2 (v1.1)
- **Batch Mode:** Test multiple connections from a file
- **JSON Output:** For automation and scripting
- **Historical Analysis:** Compare current vs. previous network state
- **Alerts:** Detect and alert on connectivity changes

### Phase 3 (v2.0)
- **Interactive TUI:** Full terminal UI with navigation and menus
- **Visual Diagrams:** Network topology graphs
- **Recommendations:** Suggest fixes for common issues
- **Integration:** Export results to Azure Monitor, Log Analytics

### Phase 4 (Future)
- **Service Mesh:** Support for AKS/Kubernetes networking
- **Multi-Cloud:** Extend to AWS, GCP connectivity
- **AI Insights:** ML-based anomaly detection

---

## 10. Risks & Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Azure API rate limiting | High | Medium | Implement caching, request throttling |
| Authentication failures in Functions | High | Low | Comprehensive Managed Identity setup docs |
| Incomplete Network Watcher coverage | Medium | Low | Fallback to direct API queries |
| Performance on large networks | Medium | Medium | Implement parallel queries, pagination |
| Breaking changes in Azure SDK | Medium | Low | Pin SDK versions, test before updates |

---

## 11. Dependencies

### 11.1 Azure Services
- Network Watcher (enabled in target regions)
- Azure CLI (for local authentication)
- Managed Identity (for Function/VM deployment)

### 11.2 RBAC Permissions
Minimum required roles:
- **Reader** on Virtual Networks, NSGs, Route Tables
- **Network Contributor** on Network Watcher (for connectivity tests)

### 11.3 External Dependencies
- Python 3.9+ runtime
- Internet access for Azure API calls
- Azure subscription with active resources

---

## 12. Timeline & Milestones

### Phase 1: MVP (4-6 weeks)
- Week 1-2: Core architecture, authentication, basic commands
- Week 3-4: Next hop, path, NSG analysis features
- Week 5-6: Testing, documentation, packaging

### Phase 2: Deployment (2 weeks)
- Week 7: Azure Functions deployment model
- Week 8: VM deployment model, final testing

### Phase 3: Release (1 week)
- Week 9: Internal release, user feedback
- Week 10: Public release, documentation site

---

## 13. Appendix

### 13.1 References
- [Azure Network Watcher Documentation](https://learn.microsoft.com/en-us/azure/network-watcher/)
- [Azure SDK for Python](https://learn.microsoft.com/en-us/python/api/overview/azure/)
- [Python Click Framework](https://click.palletsprojects.com/)
- [Python Rich Library](https://rich.readthedocs.io/)

### 13.2 Glossary
- **NSG:** Network Security Group
- **UDR:** User Defined Route
- **NVA:** Network Virtual Appliance
- **VNet:** Virtual Network
- **NIC:** Network Interface Card
- **SNAT:** Source Network Address Translation

---

## Document Control

**Version History:**

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-01-18 | Cloud Architecture Team | Initial draft |

**Approvals:**

| Role | Name | Date | Signature |
|------|------|------|-----------|
| Product Owner | TBD | TBD | TBD |
| Technical Lead | TBD | TBD | TBD |
| Security Review | TBD | TBD | TBD |

---

**Document Status:** DRAFT  
**Next Review Date:** 2026-02-01