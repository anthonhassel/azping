"""
Implementation of the 'check' command.

This command performs a comprehensive network diagnostic check.
"""

from typing import Optional, Dict, Any
import click
from azure.core.exceptions import AzureError
from azping.utils.output import (
    print_section,
    print_table,
    print_success,
    print_error,
    print_warning,
    print_key_value,
    console
)


def run_check(ctx: Any, vm_name: str, detailed: bool, export: Optional[str]) -> None:
    """
    Run comprehensive network diagnostic check.

    Args:
        ctx: CLI context with Azure clients
        vm_name: Name of VM to check
        detailed: If True, show detailed information
        export: Optional file path to export results
    """
    if not vm_name:
        print_error("VM name is required. Use --vm option.")
        raise click.Abort()

    try:
        client_manager = ctx.client_manager
        compute_client = client_manager.compute_client
        network_client = client_manager.network_client

        print_section(f"🔍 Network Diagnostic Check: {vm_name}")

        # Find the VM
        click.echo("Searching for VM...", err=True)
        vm = find_vm(compute_client, vm_name)

        if not vm:
            print_error(f"VM '{vm_name}' not found in subscription")
            raise click.Abort()

        print_success(f"Found VM: {vm.name}")

        # Display VM overview
        display_vm_overview(vm)

        # Get network interface details
        display_network_config(network_client, vm)

        # Get NSG rules (if detailed)
        if detailed:
            display_nsg_rules(network_client, vm)

        # Export if requested
        if export:
            print_info(f"Export to {export} not yet implemented")

    except AzureError as e:
        print_error(f"Azure API error: {e}")
        if ctx.verbose:
            raise
        raise click.Abort()
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        if ctx.verbose:
            raise
        raise click.Abort()


def find_vm(compute_client: Any, vm_name: str) -> Optional[Any]:
    """
    Find VM by name across all resource groups.

    Args:
        compute_client: Azure Compute client
        vm_name: VM name to search for

    Returns:
        VM object if found, None otherwise
    """
    for vm in compute_client.virtual_machines.list_all():
        if vm.name.lower() == vm_name.lower():
            return vm
    return None


def display_vm_overview(vm: Any) -> None:
    """Display VM overview information."""
    print_section("📋 VM Overview")

    data = [
        {"Property": "Name", "Value": vm.name},
        {"Property": "Resource Group", "Value": vm.id.split('/')[4]},
        {"Property": "Location", "Value": vm.location},
        {"Property": "VM Size", "Value": vm.hardware_profile.vm_size},
        {"Property": "Provisioning State", "Value": vm.provisioning_state},
    ]

    print_table(data, columns=["Property", "Value"])


def display_network_config(network_client: Any, vm: Any) -> None:
    """Display network configuration."""
    print_section("🌐 Network Configuration")

    if not vm.network_profile or not vm.network_profile.network_interfaces:
        print_warning("No network interfaces found")
        return

    for nic_ref in vm.network_profile.network_interfaces:
        nic_id = nic_ref.id
        nic_name = nic_id.split('/')[-1]
        rg_name = nic_id.split('/')[4]

        try:
            nic = network_client.network_interfaces.get(rg_name, nic_name)

            # Display NIC info
            print_key_value("Network Interface", nic.name)

            if nic.ip_configurations:
                for ip_config in nic.ip_configurations:
                    print_key_value("  Private IP", ip_config.private_ip_address)
                    print_key_value("  Allocation", ip_config.private_ip_allocation_method)

                    if ip_config.subnet:
                        subnet_name = ip_config.subnet.id.split('/')[-1]
                        vnet_name = ip_config.subnet.id.split('/')[-3]
                        print_key_value("  Subnet", subnet_name)
                        print_key_value("  VNet", vnet_name)

                    if ip_config.public_ip_address:
                        pip_name = ip_config.public_ip_address.id.split('/')[-1]
                        pip = network_client.public_ip_addresses.get(rg_name, pip_name)
                        if pip.ip_address:
                            print_key_value("  Public IP", pip.ip_address)

            # Show NSG if attached
            if nic.network_security_group:
                nsg_name = nic.network_security_group.id.split('/')[-1]
                print_key_value("  NSG", nsg_name)

        except AzureError as e:
            print_error(f"Failed to get NIC details: {e}")


def display_nsg_rules(network_client: Any, vm: Any) -> None:
    """Display NSG rules (detailed mode)."""
    print_section("🛡️  Network Security Group Rules")
    print_warning("Detailed NSG rule analysis not yet implemented")


def print_info(message: str) -> None:
    """Print info message."""
    console.print(f"[blue]ℹ[/blue] {message}")
