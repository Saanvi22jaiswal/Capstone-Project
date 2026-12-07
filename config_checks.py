import subprocess

def check_ssh():
    issues = []

    try:
        with open("/etc/ssh/sshd_config","r") as f:
            data = f.read()

            if "PasswordAuthentication yes" in data:
                issues.append("SSH Password Authentication Enabled")

            if "PermitRootLogin yes" in data:
                issues.append("SSH Root Login Enabled")

    except Exception as e:
        issues.append(str(e))

    return issues


def check_firewall():

    result = subprocess.run(
        ["sudo","ufw","status"],
        capture_output=True,
        text=True
    )

    return result.stdout


def check_open_ports():

    result = subprocess.run(
        ["ss","-tuln"],
        capture_output=True,
        text=True
    )

    return result.stdout
