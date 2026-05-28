import os
import plistlib
import uuid
import hashlib
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

R    = Fore.RED
C    = Fore.CYAN
W    = Fore.WHITE
G    = Fore.GREEN
M    = Fore.MAGENTA
Y    = Fore.YELLOW
RS   = Style.RESET_ALL
BOLD = Style.BRIGHT

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_uuid():
    return str(uuid.uuid4())

def generate_identifier(base):
    return str(uuid.UUID(hashlib.md5(base.encode()).hexdigest()))

OPERATORS = {
    "1": {
        "label": "MCI (Hamrah Avval)",
        "file":  "mci",
        "apns": [
            {"name": "mcinet", "auth": "PAP"},
            {"name": "cmcom",  "auth": "PAP"},
        ],
        "protocols": 7,
    },
    "2": {
        "label": "MTN Irancell",
        "file":  "irancell",
        "apns": [
            {"name": "mtnirancell", "auth": "PAP"},
            {"name": "SYSTEC",      "auth": "PAP"},
        ],
        "protocols": 7,
    },
    "3": {
        "label": "RighTel",
        "file":  "rightel",
        "apns": [
            {"name": "Rightel", "auth": "CHAP"},
        ],
        "protocols": 3,
    },
    "4": {
        "label": "All Operators (MCI + MTN + RighTel)",
        "file":  "all_operators",
        "apns": [
            {"name": "mcinet",      "auth": "PAP"},
            {"name": "mtnirancell", "auth": "PAP"},
            {"name": "Rightel",     "auth": "CHAP"},
        ],
        "protocols": 7,
    },
    "5": {
        "label": "Custom",
        "file":  "custom",
        "apns":  None,
        "protocols": 7,
    },
}

BANNER = f"""{G}{BOLD}
  ___  _  _ _____ ___ _  _   ___  ___  ___
 / _ \\| \\| |_   _| __| \\| | | _ \\| _ \\/ _ \\
| (_) | .` | | | | _|| .` | |  _/|   / (_) |
 \\___/|_|\\_| |_| |___|_|\\_| |_|  |_|_\\\\___/
{RS}{C}
        +----------------------------------+
        |   iPhone APN Profile Creator    |
        |       Iran Edition  v2.0        |
        |   Dev: pedram | @mostalzem      |
        +----------------------------------+
{RS}"""

def print_menu():
    print(f"\n{BOLD}{Y}+--------------------------------------+")
    print(f"|         Select Operator             |")
    print(f"+--------------------------------------+{RS}")
    for k, op in OPERATORS.items():
        print(f"  {G}[{k}]{RS} {op['label']}")
    print(f"\n  {R}[0]{RS} Exit\n")

def build_apn_entry(apn_name, auth_type, protocols, proxy="", proxy_port=""):
    return {
        "AllowedProtocolMask":                  protocols,
        "AllowedProtocolMaskInDomesticRoaming": protocols,
        "AllowedProtocolMaskInRoaming":         protocols,
        "AuthenticationType":                   auth_type,
        "DefaultProtocolMask":                  protocols,
        "EnableXLAT464":                        True,
        "Name":                                 apn_name,
        "ProxyServer":                          proxy,
        "ProxyServerPort":                      int(proxy_port) if proxy_port else 0,
    }

def build_profile(operator_key, apns_override=None, proxy="", proxy_port="", custom_label="", custom_file=""):
    op           = OPERATORS[operator_key]
    apns_list    = apns_override if apns_override else op["apns"]
    protocols    = op["protocols"]
    payload_uuid = generate_uuid()
    payload_id   = generate_identifier(payload_uuid)
    display_name = custom_label if custom_label else op["label"]
    filename     = (custom_file if custom_file else op["file"]) + ".mobileconfig"

    apn_entries = [
        build_apn_entry(a["name"], a["auth"], protocols, proxy, proxy_port)
        for a in apns_list
    ]

    config = {
        "ConsentText":           {"default": "creator : pedram | t.me/mostalzem"},
        "PayloadContent": [
            {
                "APNs":               apn_entries,
                "PayloadDisplayName": "Cellular",
                "PayloadIdentifier":  payload_id,
                "PayloadType":        "com.apple.cellular",
                "PayloadUUID":        generate_uuid(),
                "PayloadVersion":     1,
            }
        ],
        "PayloadDescription":        display_name,
        "PayloadDisplayName":        f"{display_name} | t.me/mostalzem",
        "PayloadIdentifier":         payload_id,
        "PayloadOrganization":       "pedram | t.me/mostalzem",
        "PayloadRemovalDisallowed":  False,
        "PayloadType":               "Configuration",
        "PayloadUUID":               payload_uuid,
        "PayloadVersion":            1,
        "RemovalDate":               datetime(2030, 1, 1, 0, 0, 0),
    }
    return config, filename

def save_profile(config, filename):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    with open(path, "wb") as f:
        plistlib.dump(config, f)
    return path

def print_summary(config, path):
    apns = config["PayloadContent"][0]["APNs"]
    print(f"\n{BOLD}{G}  [OK] Profile created successfully!{RS}")
    print(f"{Y}  ----------------------------------------{RS}")
    print(f"  {C}Name   :{RS} {config['PayloadDisplayName']}")
    print(f"  {C}UUID   :{RS} {config['PayloadUUID']}")
    print(f"  {C}APNs   :{RS} {len(apns)} entry/entries")
    for a in apns:
        print(f"    {G}>{RS} {a['Name']:<20} Auth: {a['AuthenticationType']}   Protocol Mask: {a['AllowedProtocolMask']}")
    print(f"  {C}File   :{RS} {path}")
    print(f"{Y}  ----------------------------------------{RS}")

def print_install_guide():
    print(f"""
{BOLD}{M}  [INSTALL GUIDE]{RS}
{Y}  ----------------------------------------{RS}
  {G}1.{RS} Send the .mobileconfig file to your iPhone
     (via Telegram, Email, or AirDrop)
  {G}2.{RS} Tap the file > Save to Files
  {G}3.{RS} Settings > VPN & Device Management
     > Install the profile
  {G}4.{RS} Settings > Cellular > Enable Data Roaming
  {G}5.{RS} Set network mode to 5G or LTE
  {G}6.{RS} Restart your iPhone
{Y}  ----------------------------------------{RS}
{BOLD}{R}  [TIPS]{RS}
  * Remove old profiles before installing a new one
  * Best results on MCI (Hamrah Avval)
  * Do NOT use two SIM cards at the same time
  * If signal drops, restart the phone
  * After midnight signal issues: switch to 2G
    and wait until morning
{Y}  ----------------------------------------{RS}
  {M}Dev: pedram  |  Telegram: @mostalzem{RS}
{Y}  ----------------------------------------{RS}
""")

def get_proxy():
    print(f"\n{C}  Proxy Settings (optional - press Enter to skip):{RS}")
    proxy = input(f"  {W}Proxy Server : {RS}").strip()
    port  = ""
    if proxy:
        port = input(f"  {W}Proxy Port   : {RS}").strip()
    return proxy, port

def custom_mode():
    print(f"\n{Y}  [Custom Mode]{RS}")
    name  = input(f"  {W}APN Name            : {RS}").strip()
    auth  = input(f"  {W}Auth (PAP/CHAP)[PAP]: {RS}").strip().upper() or "PAP"
    if auth not in ("PAP", "CHAP"):
        auth = "PAP"
    label = input(f"  {W}Profile Label [Custom]: {RS}").strip() or "Custom"
    return [{"name": name, "auth": auth}], label

def main():
    clear()
    print(BANNER)

    while True:
        print_menu()
        choice = input(f"{BOLD}{W}  Select: {RS}").strip()

        if choice == "0":
            print(f"\n{G}  Bye!\n{RS}")
            break

        if choice not in OPERATORS:
            print(f"{R}  Invalid choice!{RS}")
            continue

        proxy, port = get_proxy()

        apns_override = None
        custom_label  = ""

        if choice == "5":
            apns_override, custom_label = custom_mode()

        config, filename = build_profile(choice, apns_override, proxy, port, custom_label)
        path = save_profile(config, filename)
        print_summary(config, path)
        print_install_guide()

        again = input(f"{C}  Create another profile? (y/n): {RS}").strip().lower()
        if again != "y":
            print(f"\n{G}  Done. Good luck!\n{RS}")
            break
        clear()
        print(BANNER)

if __name__ == "__main__":
    main()
