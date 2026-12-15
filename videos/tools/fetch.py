import json,sys,subprocess,hashlib,os
for a in json.loads(sys.stdin.read())["assets"]:
    subprocess.run(["curl","-sS","-o",a["name"],a["download_url"]],check=True)
    h=hashlib.sha256(open(a["name"],"rb").read()).hexdigest()
    print(a["name"], os.path.getsize(a["name"])==a["size"] and h==a["sha256"])
