import socket

INPUT_FILE = "pasted.txt"
OUTPUT_FILE = "asn_results.csv"

WHOIS_SERVER = "whois.cymru.com"
WHOIS_PORT = 43


def query_cymru(prefixes):
    """
    Query Team Cymru WHOIS for a list of prefixes
    """
    query = "begin\nverbose\n" + "\n".join(prefixes) + "\nend\n"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((WHOIS_SERVER, WHOIS_PORT))
        s.sendall(query.encode())
        response = b""

        while True:
            data = s.recv(4096)
            if not data:
                break
            response += data

    return response.decode(errors="ignore")


def parse_response(response):
    """
    Parse WHOIS response into structured rows
    """
    lines = response.splitlines()
    results = []

    for line in lines:
        if line.startswith("AS") or not line.strip():
            continue

        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 7:
            asn, ip, bgp_prefix, cc, registry, allocated, as_name = parts
            results.append(
                (bgp_prefix, asn, as_name, cc)
            )

    return results


def main():
    with open(INPUT_FILE) as f:
        prefixes = [line.strip() for line in f if line.strip()]

    print(f"Querying ASN info for {len(prefixes)} prefixes...")

    response = query_cymru(prefixes)
    results = parse_response(response)

    with open(OUTPUT_FILE, "w") as f:
        f.write("Prefix,ASN,AS_Name,Country\n")
        for row in results:
            f.write(",".join(row) + "\n")

    print(f"Done. Results saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
