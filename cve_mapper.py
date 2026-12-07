import requests

API = "https://services.nvd.nist.gov/rest/json/cves/2.0"

def get_cve(keyword):

    try:
        url = f"{API}?keywordSearch={keyword}"

        response = requests.get(url)

        data = response.json()

        cves = []

        for item in data.get("vulnerabilities",[])[:3]:

            cve_id = item["cve"]["id"]

            cves.append(cve_id)

        return cves

    except:

        return []
