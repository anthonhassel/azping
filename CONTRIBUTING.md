# Contributing to azping

Thank you for considering contributing to azping! This document provides guidelines and instructions for contributing.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- Git
- Azure subscription (for testing)
- Azure CLI

### Development Setup

1. **Fork and clone the repository**

```bash
git clone https://github.com/yourusername/azping.git
cd azping
```

2. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install development dependencies**

```bash
pip install -r requirements-dev.txt
pip install -e .
```

4. **Verify installation**

```bash
azping --version
pytest
```

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Use descriptive branch names:
- `feature/add-vpn-diagnostics`
- `fix/nsg-rule-parsing`
- `docs/update-readme`

### 2. Make Your Changes

- Write clean, readable code
- Follow PEP 8 style guidelines
- Add docstrings to functions and classes
- Update tests for your changes
- Update documentation if needed

### 3. Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=azping

# Run specific test file
pytest tests/test_your_feature.py
```

### 4. Code Quality Checks

```bash
# Format code
black azping tests

# Lint
flake8 azping tests

# Type checking
mypy azping
```

### 5. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git commit -m "Add VPN gateway diagnostics

- Implement gateway status check
- Add connection health monitoring
- Include BGP route information
"
```

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Code Style

### Python Style Guide

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use Black for formatting (line length: 100)
- Use type hints for function signatures
- Write docstrings for all public functions and classes

### Example

```python
from typing import Optional, List

def get_vm_network_info(
    vm_name: str,
    resource_group: Optional[str] = None
) -> List[dict]:
    """
    Get network information for a VM.

    Args:
        vm_name: Name of the virtual machine
        resource_group: Optional resource group name

    Returns:
        List of network interface configurations

    Raises:
        AzureError: If VM is not found or API call fails
    """
    # Implementation
    pass
```

## Testing Guidelines

### Writing Tests

- Place tests in the `tests/` directory
- Name test files as `test_*.py`
- Use pytest fixtures for common setup
- Mock Azure API calls to avoid actual Azure calls
- Aim for >80% code coverage

### Example Test

```python
import pytest
from unittest.mock import Mock, patch
from azping.core.auth import get_credential

def test_get_credential_success():
    """Test successful credential retrieval."""
    with patch('azping.core.auth.DefaultAzureCredential') as mock_cred:
        mock_cred.return_value.get_token.return_value = Mock(token="test-token")
        credential = get_credential()
        assert credential is not None

def test_get_credential_failure():
    """Test credential retrieval failure."""
    with patch('azping.core.auth.DefaultAzureCredential') as mock_cred:
        mock_cred.side_effect = Exception("Auth failed")
        with pytest.raises(Exception):
            get_credential()
```

## Documentation

### Code Documentation

- Add docstrings to all public functions, classes, and methods
- Use Google-style docstrings
- Include examples in docstrings when helpful

### User Documentation

- Update README.md for new features
- Add usage examples
- Update command help text
- Create wiki pages for complex features

## Pull Request Process

### Before Submitting

- [ ] All tests pass
- [ ] Code is formatted with Black
- [ ] No linting errors
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] Branch is up to date with main

### PR Description Template

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe the tests you ran and how to reproduce

## Checklist
- [ ] Tests pass
- [ ] Code formatted
- [ ] Documentation updated
- [ ] No breaking changes (or documented if yes)
```

### Review Process

1. Automated checks will run (tests, linting)
2. Maintainers will review your code
3. Address any feedback
4. Once approved, your PR will be merged

## Feature Requests and Bug Reports

### Bug Reports

Include:
- azping version (`azping --version`)
- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages/stack traces

### Feature Requests

Include:
- Use case description
- Proposed solution
- Alternative solutions considered
- Additional context

## Community Guidelines

- Be respectful and inclusive
- Provide constructive feedback
- Help others when you can
- Follow the code of conduct

## Questions?

- Open a GitHub Discussion
- Check existing issues and PRs
- Review the documentation

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
