import argparse
from remote_audit import remote_scan
from config_checks import check_ssh,check_firewall,check_open_ports
from cve_mapper import get_cve
from remediation import *
from utils import log
import json
from datetime import datetime


def run_audit():

    log("Security audit started")

    report = {}

    print("\nRunning Security Audit...\n")

    ssh = check_ssh()

    if ssh:

        print("SSH Issues Found:")

        for issue in ssh:

            print("-",issue)

            cves = get_cve(issue)

            log("Detected issue: " + issue)

            if cves:

                print("Related CVEs:",cves)

    else:

        print("No SSH issues found")

    firewall = check_firewall()

    log("Firewall status checked")

    print("\nFirewall Status:\n")

    print(firewall)

    ports = check_open_ports()

    log("Open ports scanned")

    print("\nOpen Ports:\n")

    print(ports)

    report = {
        "timestamp":str(datetime.now()),
        "ssh_issues":ssh,
        "firewall_status":firewall,
        "open_ports":ports
    }

    filename = "reports/report_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"

    with open(filename,"w") as f:

        json.dump(report,f,indent=4)

    print("\nReport saved:",filename)

    log("Report generated: " + filename)


def run_fix():

    print("\nApplying Security Fixes...\n")

    fix_ssh_password_auth()

    fix_root_login()

    enable_firewall()


parser = argparse.ArgumentParser()

parser.add_argument("--scan",help="Run security audit",action="store_true")

parser.add_argument("--fix",help="Fix detected vulnerabilities",action="store_true")

parser.add_argument("--remote", help="Audit remote system IP")

args = parser.parse_args()

if args.scan:

    run_audit()

elif args.fix:

    run_fix()

elif args.remote:

    host = args.remote

    username = input("Enter SSH username: ")

    password = input("Enter SSH password: ")

    remote_scan(host, username, password)

else:

    print("Usage:")
    print("python audit_tool.py --scan")
    print("python audit_tool.py --fix")
