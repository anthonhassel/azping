# Getting Started with azping

This guide will help you set up and start developing azping.

## Prerequisites

✅ **Required:**
- Python 3.9 or higher
- Git
- Azure CLI (`az`)
- Active Azure subscription

✅ **Recommended:**
- VS Code or PyCharm
- Basic knowledge of Azure networking (VNets, NSGs)
- Familiarity with Python and Click framework

## Quick Setup (5 minutes)

### Option 1: Automated Setup (macOS/Linux)

```bash
# Run the setup script
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Authenticate with Azure
az login

# Verify installation
azping --version
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements-dev.txt

# 3. Install azping in development mode
pip install -e .

# 4. Authenticate with Azure
az login

# 5. Verify installation
azping --help
```

## First Steps

### 1. Verify Authentication

```bash
# Check that Azure CLI is authenticated
az account show

# List your VMs to find a test VM
az vm list --output table
```

### 2. Try the `check` Command

```bash
# Replace 'myvm' with an actual VM name from your subscription
azping check --vm myvm
```

**Expected output:**
- VM overview (name, location, size, status)
- Network configuration (private IP, VNet, subnet)
- Network interface details
- NSG information (if attached)

### 3. Explore Other Commands

```bash
# Show help for all commands
azping --help

# Show help for specific command
azping check --help
azping path --help
azping test --help

# Use verbose mode for debugging
azping --verbose check --vm myvm
```

## Development Workflow

### 1. Make Changes

Edit files in the `azping/` directory:

```
azping/
├── cli/
│   ├── main.py              # Main CLI entry point
│   └── commands/
│       └── check.py         # 'check' command implementation
├── core/
│   ├── auth.py              # Authentication logic
│   └── azure_client.py      # Azure SDK client management
└── utils/
    └── output.py            # Terminal formatting
```

### 2. Test Your Changes

```bash
# Run all tests
pytest

# Run specific test
pytest tests/test_basic.py

# Run with coverage
pytest --cov=azping
```

### 3. Test CLI Locally

Since you installed with `pip install -e .`, changes are immediately reflected:

```bash
# Edit code in azping/cli/main.py
# Then immediately test:
azping --help  # Shows your changes
```

### 4. Code Quality

```bash
# Format code
black azping tests

# Check linting
flake8 azping tests

# Type checking
mypy azping
```

## Project Structure Explained

```
azping/
├── azping/                  # Main package
│   ├── __init__.py         # Package initialization, version
│   ├── cli/                # CLI interface
│   │   ├── main.py        # Click CLI entry point
│   │   └── commands/      # Individual command implementations
│   ├── core/              # Core business logic
│   │   ├── auth.py        # Azure authentication
│   │   └── azure_client.py # Azure SDK clients
│   └── utils/             # Utilities
│       └── output.py      # Terminal output formatting (Rich)
├── tests/                 # Unit tests
├── docs/                  # Documentation
├── PRD.md                 # Product requirements
├── SKILLS.md              # Required technical skills
├── README.md              # Main documentation
├── CONTRIBUTING.md        # Contribution guidelines
├── pyproject.toml         # Package configuration
├── requirements.txt       # Production dependencies
└── requirements-dev.txt   # Development dependencies
```

## What's Implemented (v0.1.0)

✅ **Core Infrastructure:**
- Project structure and packaging
- Azure authentication (DefaultAzureCredential)
- Azure SDK client management
- CLI framework with Click
- Terminal output formatting with Rich

✅ **Commands:**
- `azping --version` - Show version
- `azping check --vm <name>` - Basic VM network diagnostic (partial)
- `azping path` - Placeholder
- `azping test` - Placeholder
- `azping nsg` - Placeholder
- `azping nexthop` - Placeholder

## What's Next to Implement

🚧 **High Priority (MVP - v0.1.0):**
1. Complete `azping check` command:
   - Effective routes
   - NSG effective rules
   - VNet peering status
   - Gateway information
   - Health indicators

2. Implement `azping path`:
   - Network path discovery algorithm
   - VNet peering traversal
   - Next-hop resolution
   - ASCII diagram visualization

3. Implement `azping nsg`:
   - Effective NSG rule evaluation
   - Allow/Deny verdict
   - Rule priority display

4. Implement `azping test`:
   - Network Watcher connectivity check
   - TCP port testing
   - Latency measurement

📋 **Medium Priority (v0.2.0):**
- Next-hop analysis
- Spoke-to-spoke diagnostics
- VPN/ExpressRoute gateway status
- Route table analysis

## Common Development Tasks

### Add a New Command

1. Create command file: `azping/cli/commands/mycommand.py`
2. Implement command logic
3. Register command in `azping/cli/main.py`
4. Add tests in `tests/test_mycommand.py`
5. Update help text and README

### Add Azure API Integration

1. Add client method in `azping/core/azure_client.py`
2. Handle errors gracefully
3. Add type hints
4. Write unit tests with mocks

### Debug Issues

```bash
# Use verbose mode
azping --verbose check --vm myvm

# Use Python debugger
python -m pdb -m azping.cli.main check --vm myvm

# Check logs
export AZURE_LOG_LEVEL=DEBUG
azping check --vm myvm
```

## Troubleshooting

### "Authentication failed"

```bash
# Re-authenticate with Azure CLI
az login

# Verify account
az account show

# Set specific subscription
az account set --subscription <subscription-id>
```

### "VM not found"

```bash
# List VMs in subscription
az vm list --output table

# Specify subscription explicitly
azping --subscription <id> check --vm myvm
```

### Import errors

```bash
# Reinstall in development mode
pip install -e .

# Or reinstall dependencies
pip install -r requirements-dev.txt
```

## Resources

- **Azure SDK Docs**: https://learn.microsoft.com/en-us/python/api/overview/azure/
- **Click Docs**: https://click.palletsprojects.com/
- **Rich Docs**: https://rich.readthedocs.io/
- **Azure Network Watcher**: https://learn.microsoft.com/en-us/azure/network-watcher/

## Getting Help

- Check existing GitHub Issues
- Review PRD.md for requirements
- Check SKILLS.md for technical background
- Ask in GitHub Discussions

---

Happy coding! 🚀
