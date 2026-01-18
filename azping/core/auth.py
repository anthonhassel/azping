"""
Authentication module for Azure credentials.

Handles authentication using DefaultAzureCredential, which supports:
- Environment variables
- Managed Identity
- Azure CLI credentials
- Interactive browser login
"""

from typing import Optional
from azure.identity import DefaultAzureCredential, AzureCliCredential
from azure.core.credentials import TokenCredential
from azure.core.exceptions import ClientAuthenticationError
import click


class AzureAuthenticator:
    """Handles Azure authentication for azping."""

    def __init__(self) -> None:
        self._credential: Optional[TokenCredential] = None

    def get_credential(self, use_cli_only: bool = False) -> TokenCredential:
        """
        Get Azure credential for authentication.

        Args:
            use_cli_only: If True, only use Azure CLI credentials

        Returns:
            TokenCredential for Azure API authentication

        Raises:
            click.ClickException: If authentication fails
        """
        if self._credential:
            return self._credential

        try:
            if use_cli_only:
                click.echo("Using Azure CLI credentials...", err=True)
                self._credential = AzureCliCredential()
            else:
                click.echo("Authenticating with Azure...", err=True)
                self._credential = DefaultAzureCredential()

            # Test the credential
            self._test_credential(self._credential)
            return self._credential

        except ClientAuthenticationError as e:
            raise click.ClickException(
                f"Authentication failed: {e}\n"
                "Please run 'az login' to authenticate with Azure."
            )
        except Exception as e:
            raise click.ClickException(
                f"Unexpected authentication error: {e}"
            )

    def _test_credential(self, credential: TokenCredential) -> None:
        """
        Test if credential is valid by requesting a token.

        Args:
            credential: The credential to test

        Raises:
            ClientAuthenticationError: If credential is invalid
        """
        try:
            # Request token for Azure Resource Manager scope
            token = credential.get_token("https://management.azure.com/.default")
            if not token:
                raise ClientAuthenticationError("Failed to obtain authentication token")
        except Exception as e:
            raise ClientAuthenticationError(f"Credential test failed: {e}")


# Singleton instance
_authenticator = AzureAuthenticator()


def get_credential(use_cli_only: bool = False) -> TokenCredential:
    """
    Get Azure credential for authentication.

    Args:
        use_cli_only: If True, only use Azure CLI credentials

    Returns:
        TokenCredential for Azure API authentication
    """
    return _authenticator.get_credential(use_cli_only)
