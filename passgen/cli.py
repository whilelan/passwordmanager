"""PassGen CLI"""
import click
import secrets
import string

@click.command()
@click.option("--length", "-l", default=16)
@click.option("--count", "-c", default=1)
def main(length, count):
    """Generate secure passwords."""
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    for _ in range(count):
        pwd = ''.join(secrets.choice(chars) for _ in range(length))
        click.echo(pwd)

if __name__ == "__main__":
    main()
