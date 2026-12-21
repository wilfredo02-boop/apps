"""Weekly data refresh for funds.json.
Fill in fetch_funds() once you have Disclose Register API access
(https://portal.api.business.govt.nz/api/disclose). Until then the job does nothing.
Each fund must look like: {"m":manager,"n":name,"t":type,"r":5yr return or null,"fee":pct,"k":risk 1-7,"z":size NZ$m}
Types: D diversified, G global shares, A Australasian shares, B NZ bonds, I international bonds, P property, C cash."""
import json, os, datetime, sys
KEY = os.environ.get("DISCLOSE_API_KEY")
ORG = os.environ.get("DISCLOSE_ORG_ID")

def fetch_funds():
    raise NotImplementedError("Call /offers, /offer/{n}/funds and /fund/{n} here, then map fields.")

if not KEY:
    print("No DISCLOSE_API_KEY set; leaving funds.json unchanged."); sys.exit(0)
funds = fetch_funds()
ok = [f for f in funds if all(k in f for k in ("m","n","t","fee","k")) and 1 <= f["k"] <= 7]
if len(ok) < 0.8 * len(json.load(open("funds.json"))["funds"]):
    sys.exit("Too few valid funds; keeping the old file.")
json.dump({"updated": datetime.date.today().isoformat(), "funds": ok}, open("funds.json","w"), separators=(",",":"))
