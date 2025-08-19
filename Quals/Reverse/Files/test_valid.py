import requests
import json
import urllib.request

def validate_host(hn, code):
    data = json.dumps({"hostname": hn, "key": code}).encode("utf-8")
    req = urllib.request.Request("http://44.248.47.79:1350/host_validation",
                                data=data,
                                headers={"Content-Type": "application/json"},
                                method="POST")
    with urllib.request.urlopen(req) as r:
        print("Respuesta:", r.read().decode())

# Example usage:
hostname = "hackdef-jgomez1" 
code = "60132216"
validate_host(hostname, code)
