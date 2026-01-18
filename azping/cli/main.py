"""
Main CLI entry point for azping.
"""

import click
from azping import __version__
from azping.core.auth import get_credential
from azping.core.azure_client import AzureClientManager
from azping.utils.output import print_error, print_info


# Global context object to share across commands
class AzpingContext:
    """Context object for azping CLI."""

    def __init__(self) -> None:
        self.credential = None
        self.client_manager = None
        self.verbose = False


pass_context = click.make_pass_decorator(AzpingContext, ensure=True)


@click.group()
@click.option(
    '--subscription',
    '-s',
    help='Azure subscription ID to use',
    envvar='AZURE_SUBSCRIPTION_ID'
)
@click.option(
    '--verbose',
    '-v',
    is_flag=True,
    help='Enable verbose output'
)
@click.version_option(version=__version__, prog_name='azping')
@click.pass_context
def cli(ctx: click.Context, subscription: str, verbose: bool) -> None:
    """
    azping - Azure Network Diagnostic Tool

    Quickly troubleshoot Azure network connectivity issues from the command line.

    Examples:

      # Check complete network configuration for a VM
      azping check --vm myvm

      # Show network path between two VMs
      azping path --source-vm vm1 --dest-vm vm2

      # Test port connectivity
      azping test --source-vm vm1 --dest-ip 10.0.1.4 --port 443

      # Analyze NSG rules
      azping nsg --source-vm vm1 --dest-ip 10.0.1.4 --port 443

    For more information on a specific command, run:
      azping COMMAND --help
    """
    ctx.obj = AzpingContext()
    ctx.obj.verbose = verbose

    if verbose:
        print_info("Verbose mode enabled")

    # Initialize authentication and clients
    try:
        ctx.obj.credential = get_credential()
        ctx.obj.client_manager = AzureClientManager(
            ctx.obj.credential,
            subscription_id=subscription
        )
    except Exception as e:
        if verbose:
            raise
        print_error(f"Initialization failed: {e}")
        ctx.exit(1)


@cli.command()
@pass_context
def version(ctx: AzpingContext) -> None:
    """Show azping version information."""
    click.echo(f"azping version {__version__}")
    click.echo("Azure Network Diagnostic Tool")


@cli.command()
@click.option('--vm', help='VM name to check')
@click.option('--detailed', is_flag=True, help='Show detailed configuration')
@click.option('--export', help='Export report to file')
@pass_context
def check(ctx: AzpingContext, vm: str, detailed: bool, export: str) -> None:
    """
    Run comprehensive network diagnostic check.

    This is the recommended first command to run when troubleshooting.
    It gathers all essential network information including:
    - VM/NIC details
    - VNet configuration
    - NSG rules
    - Effective routes
    - Peering status
    - Gateway information

    Examples:

      # Basic check
      azping check --vm prod-web-vm

      # Detailed check with all NSG rules
      azping check --vm prod-web-vm --detailed

      # Export results to file
      azping check --vm prod-web-vm --export report.txt
    """
    from azping.cli.commands.check import run_check
    run_check(ctx, vm, detailed, export)


@cli.command()
@click.option('--source-vm', help='Source VM name')
@click.option('--source-ip', help='Source IP address')
@click.option('--dest-vm', help='Destination VM name')
@click.option('--dest-ip', help='Destination IP address')
@pass_context
def path(
    ctx: AzpingContext,
    source_vm: str,
    source_ip: str,
    dest_vm: str,
    dest_ip: str
) -> None:
    """
    Show complete network traffic path.

    Displays the full path from source to destination including:
    - All network hops
    - VNet peering connections
    - Network Virtual Appliances (NVAs)
    - VPN/ExpressRoute gateways

    Examples:

      # Path between two VMs
      azping path --source-vm spoke1-vm --dest-vm spoke2-vm

      # Path from VM to IP address
      azping path --source-vm myvm --dest-ip 192.168.1.10
    """
    print_info("Network path analysis coming soon!")
    click.echo(f"Source: {source_vm or source_ip}")
    click.echo(f"Destination: {dest_vm or dest_ip}")


@cli.command()
@click.option('--source-vm', help='Source VM name')
@click.option('--dest-ip', help='Destination IP address')
@click.option('--port', default=443, help='Destination port (default: 443)')
@click.option('--protocol', default='tcp', type=click.Choice(['tcp', 'udp', 'icmp']), help='Protocol')
@pass_context
def test(
    ctx: AzpingContext,
    source_vm: str,
    dest_ip: str,
    port: int,
    protocol: str
) -> None:
    """
    Test port connectivity.

    Tests actual network connectivity from source to destination.

    Examples:

      # Test HTTPS connectivity
      azping test --source-vm myvm --dest-ip 10.0.1.4 --port 443

      # Test SSH connectivity
      azping test --source-vm myvm --dest-ip 10.0.1.4 --port 22

      # Test UDP DNS
      azping test --source-vm myvm --dest-ip 8.8.8.8 --port 53 --protocol udp
    """
    print_info("Port connectivity test coming soon!")
    click.echo(f"Source: {source_vm}")
    click.echo(f"Destination: {dest_ip}:{port} ({protocol})")


@cli.command()
@click.option('--source-vm', help='Source VM name')
@click.option('--source-ip', help='Source IP address')
@click.option('--dest-ip', help='Destination IP address')
@click.option('--port', default=443, help='Destination port')
@pass_context
def nsg(
    ctx: AzpingContext,
    source_vm: str,
    source_ip: str,
    dest_ip: str,
    port: int
) -> None:
    """
    Analyze NSG (Network Security Group) rules.

    Shows effective NSG rules for a connection including:
    - Inbound rules at destination
    - Outbound rules at source
    - Allow/Deny verdict
    - Priority order

    Examples:

      # Check NSG rules for HTTPS
      azping nsg --source-vm myvm --dest-ip 10.0.1.4 --port 443

      # Check if SSH is allowed
      azping nsg --source-ip 203.0.113.5 --dest-ip 10.0.1.4 --port 22
    """
    print_info("NSG analysis coming soon!")


@cli.command()
@click.option('--source-vm', help='Source VM name')
@click.option('--dest-ip', help='Destination IP address')
@pass_context
def nexthop(ctx: AzpingContext, source_vm: str, dest_ip: str) -> None:
    """
    Show next hop for traffic.

    Displays the next hop type and IP address for traffic routing.

    Examples:

      # Check next hop for internet traffic
      azping nexthop --source-vm myvm --dest-ip 8.8.8.8

      # Check next hop for internal traffic
      azping nexthop --source-vm myvm --dest-ip 10.1.2.5
    """
    print_info("Next hop analysis coming soon!")


if __name__ == '__main__':
    cli()
