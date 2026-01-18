"""
Azure client management for Network Watcher, Network, and Compute APIs.
"""

from typing import Optional
from azure.mgmt.network import NetworkManagementClient
from azure.mgmt.compute import ComputeManagementClient
from azure.mgmt.resource import SubscriptionClient
from azure.core.credentials import TokenCredential
from azure.core.exceptions import AzureError
import click


class AzureClientManager:
    """Manages Azure SDK clients for azping."""

    def __init__(self, credential: TokenCredential, subscription_id: Optional[str] = None):
        """
        Initialize Azure client manager.

        Args:
            credential: Azure credential for authentication
            subscription_id: Azure subscription ID (if None, will use default)
        """
        self.credential = credential
        self._subscription_id = subscription_id
        self._network_client: Optional[NetworkManagementClient] = None
        self._compute_client: Optional[ComputeManagementClient] = None

    @property
    def subscription_id(self) -> str:
        """
        Get the subscription ID to use.

        Returns:
            Subscription ID

        Raises:
            click.ClickException: If subscription ID cannot be determined
        """
        if self._subscription_id:
            return self._subscription_id

        # Try to get default subscription from Azure CLI
        try:
            sub_client = SubscriptionClient(self.credential)
            subscriptions = list(sub_client.subscriptions.list())

            if not subscriptions:
                raise click.ClickException(
                    "No Azure subscriptions found. Please check your account."
                )

            # Use first subscription as default
            self._subscription_id = subscriptions[0].subscription_id
            click.echo(
                f"Using subscription: {subscriptions[0].display_name} "
                f"({self._subscription_id})",
                err=True
            )
            return self._subscription_id

        except AzureError as e:
            raise click.ClickException(
                f"Failed to list subscriptions: {e}\n"
                "Please specify subscription with --subscription option."
            )

    @property
    def network_client(self) -> NetworkManagementClient:
        """
        Get Network Management client.

        Returns:
            NetworkManagementClient instance
        """
        if not self._network_client:
            self._network_client = NetworkManagementClient(
                self.credential,
                self.subscription_id
            )
        return self._network_client

    @property
    def compute_client(self) -> ComputeManagementClient:
        """
        Get Compute Management client.

        Returns:
            ComputeManagementClient instance
        """
        if not self._compute_client:
            self._compute_client = ComputeManagementClient(
                self.credential,
                self.subscription_id
            )
        return self._compute_client
