# azping - Azure Network Diagnostic Tool

A powerful command-line tool for troubleshooting Azure network connectivity issues. Quickly diagnose VNet peering, NSG rules, routing, and connectivity problems without leaving your terminal.

## Features

- **Comprehensive Network Checks**: Get complete network configuration for VMs, subnets, and VNets
- **Traffic Path Analysis**: Visualize network paths from source to destination
- **NSG Rule Analysis**: See effective security rules and allow/deny verdicts
- **Port Connectivity Testing**: Test actual TCP/UDP connectivity
- **Next-Hop Analysis**: Understand routing decisions
- **Spoke-to-Spoke Diagnostics**: Troubleshoot hub-and-spoke topologies
- **Beautiful Terminal Output**: Color-coded tables and clear formatting using Rich

## Installation

### Prerequisites

- Python 3.9 or higher
- Azure CLI installed and configured (`az login`)
- Active Azure subscription

### Install from Source

```bash
# Clone the repository
git clone https://github.com/yourusername/azping.git
cd azping

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Install from PyPI (Coming Soon)

```bash
pip install azping
```

## Quick Start

### 1. Authenticate with Azure

```bash
az login
```

### 2. Run Your First Diagnostic

```bash
# Check complete network configuration for a VM
azping check --vm myvm

# Show network path between two VMs
azping path --source-vm vm1 --dest-vm vm2

# Test port connectivity
azping test --source-vm vm1 --dest-ip 10.0.1.4 --port 443
```

## Usage Examples

### Comprehensive Network Check

The `check` command is the recommended first step when troubleshooting:

```bash
# Basic check
azping check --vm prod-web-vm

# Detailed check with all NSG rules
azping check --vm prod-web-vm --detailed

# Export results to file
azping check --vm prod-web-vm --export report.txt

# Check entire subnet
azping check --subnet prod-subnet

# Check VNet and all peerings
azping check --vnet hub-vnet
```

### Network Path Analysis

```bash
# Path between two VMs
azping path --source-vm spoke1-vm --dest-vm spoke2-vm

# Path from VM to on-premises server
azping path --source-vm azure-vm --dest-ip 192.168.1.10

# Path to internet
azping path --source-vm myvm --dest-ip 8.8.8.8
```

### NSG Rule Analysis

```bash
# Check NSG rules for HTTPS traffic
azping nsg --source-vm vm1 --dest-vm vm2 --port 443

# Check if SSH is allowed from specific IP
azping nsg --source-ip 203.0.113.5 --dest-vm prod-vm --port 22

# Show all effective rules for a VM
azping nsg --vm prod-vm --show-all
```

### Port Connectivity Testing

```bash
# Test HTTPS connectivity
azping test --source-vm myvm --dest-ip 10.0.1.4 --port 443

# Test SSH
azping test --source-vm myvm --dest-ip 10.0.1.4 --port 22

# Test UDP DNS
azping test --source-vm myvm --dest-ip 8.8.8.8 --port 53 --protocol udp

# Continuous ping test
azping ping --source-vm myvm --dest-ip 10.0.1.4 --count 10
```

### Next-Hop Analysis

```bash
# Check next hop for internet traffic
azping nexthop --source-vm myvm --dest-ip 8.8.8.8

# Check next hop for internal traffic
azping nexthop --source-vm myvm --dest-ip 10.1.2.5
```

### Spoke-to-Spoke Diagnostics

```bash
# Diagnose spoke-to-spoke connectivity
azping spoke-to-spoke --source-vnet spoke1 --dest-vnet spoke2

# Check hub configuration
azping hub-check --hub-vnet hub-vnet --spoke-vnet spoke1
```

## Global Options

```bash
--subscription, -s    Azure subscription ID (or set AZURE_SUBSCRIPTION_ID env var)
--verbose, -v         Enable verbose output for debugging
--output             Output format: table (default), json
--no-color           Disable colored output
--help               Show help message
```

## Authentication

azping uses Azure DefaultAzureCredential, which supports multiple authentication methods in order:

1. **Environment variables** (AZURE_CLIENT_ID, AZURE_TENANT_ID, AZURE_CLIENT_SECRET)
2. **Managed Identity** (when running in Azure VMs/Functions)
3. **Azure CLI** credentials (`az login`)
4. **Interactive browser** login

### For Local Development

```bash
az login
```

### For Azure VMs/Functions

Enable Managed Identity and assign appropriate RBAC roles:

- **Reader** on Virtual Networks, NSGs, Route Tables
- **Network Contributor** on Network Watcher (for connectivity tests)

## Project Structure

```
azping/
├── azping/
│   ├── __init__.py
│   ├── cli/
│   │   ├── main.py          # CLI entry point
│   │   └── commands/        # Command implementations
│   ├── core/
│   │   ├── auth.py          # Authentication
│   │   └── azure_client.py  # Azure SDK clients
│   └── utils/
│       └── output.py        # Terminal formatting
├── tests/                   # Unit tests
├── docs/                    # Documentation
├── pyproject.toml          # Package configuration
├── requirements.txt        # Dependencies
└── README.md
```

## Development

### Setup Development Environment

```bash
# Clone and install
git clone https://github.com/yourusername/azping.git
cd azping
python -m venv venv
source venv/bin/activate

# Install with dev dependencies
pip install -r requirements-dev.txt
pip install -e .
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=azping --cov-report=html

# Run specific test file
pytest tests/test_auth.py
```

### Code Quality

```bash
# Format code
black azping tests

# Lint
flake8 azping tests

# Type checking
mypy azping
```

## Roadmap

### v0.1.0 (Current - MVP)
- [x] Basic project structure
- [x] Authentication with Azure
- [x] Basic CLI framework
- [x] `check` command (partial implementation)
- [ ] Complete NSG rule analysis
- [ ] Network path visualization
- [ ] Port connectivity testing

### v0.2.0
- [ ] Next-hop analysis
- [ ] Spoke-to-spoke diagnostics
- [ ] VPN/ExpressRoute gateway status
- [ ] Effective routes display

### v1.0.0
- [ ] Complete all core features
- [ ] Comprehensive test coverage
- [ ] Full documentation
- [ ] PyPI package

### v2.0.0 (Future)
- [ ] Interactive TUI mode
- [ ] Visual network diagrams
- [ ] Batch testing mode
- [ ] Export to multiple formats

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see LICENSE file for details

## Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/azping/issues)
- **Documentation**: [Wiki](https://github.com/yourusername/azping/wiki)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/azping/discussions)

## Acknowledgments

- Built with [Click](https://click.palletsprojects.com/) for CLI framework
- Terminal formatting by [Rich](https://rich.readthedocs.io/)
- Azure SDK for Python
- Inspired by traditional networking tools like ping, traceroute, and mtr

---

**Status**: 🚧 Early Development (v0.1.0)

For detailed product requirements, see [PRD.md](PRD.md)
