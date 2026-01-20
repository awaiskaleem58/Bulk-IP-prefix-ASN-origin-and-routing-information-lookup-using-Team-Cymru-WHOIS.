# Bulk-IP-prefix-ASN-origin-and-routing-information-lookup-using-Team-Cymru-WHOIS.
bgp asn whois networking noc ip-prefix routing team-cymru
This script allows bulk retrieval of ASN, origin, and routing details for IP prefixes using the Team Cymru WHOIS service.

It reads IP prefixes from a file, performs a single bulk WHOIS query, parses the response, and exports the results to a CSV file.

This tool is useful for NOC engineers, network operators, and security teams who need quick visibility into BGP origin ASNs and related metadata.


# Input file
pasted.txt   # one IP prefix per line

# Run the script
python3 asn_lookup.py

# Output
asn_results.csv
