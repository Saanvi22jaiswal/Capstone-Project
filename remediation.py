import subprocess
from utils import log

def fix_ssh_password_auth():

    print("Disabling SSH Password Authentication...")

    log("Fixing SSH Password Authentication")

    subprocess.run(
        ["sudo","sed","-i",
        "s/PasswordAuthentication yes/PasswordAuthentication no/g",
        "/etc/ssh/sshd_config"]
    )

    subprocess.run(["sudo","systemctl","restart","ssh"])

    log("SSH Password Authentication Disabled")

    print("SSH Password Authentication Disabled")


def fix_root_login():

    print("Disabling SSH Root Login...")

    log("Fixing SSH Root login")

    subprocess.run(
        ["sudo","sed","-i",
        "s/PermitRootLogin yes/PermitRootLogin no/g",
        "/etc/ssh/sshd_config"]
    )

    subprocess.run(["sudo","systemctl","restart","ssh"])

    log("Root login disabled")

    print("Root Login Disabled")


def enable_firewall():

    print("Enabling Firewall...")

    subprocess.run(["sudo","ufw","enable"])

    log("Firewall enabled")

    print("Firewall Enabled")
