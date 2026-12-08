import json,os,sys
b="conception/prototypes/pharmacologie/donnees"
L=lambda p:json.load(open(os.path.join(b,p),encoding="utf-8"))
c=L("carte.json"); err=[]
org=set()
for r in c["regions"]:
    for s in r["systemes"]:
        if s["systeme"] not in c["systemes"]: err.append(("sys",s["systeme"]))
        org.update(s["organes"])
org|=set(c["organes"])
print(len(c["regions"]),len(c["systemes"]),len(org),len(c["organes"]))
meds=set(f[:-5] for f in os.listdir(b+"/medicaments"))
npat=ng=naucune=0
for o in sorted(org):
    p=f"organes/{o}.json"
    if not os.path.exists(os.path.join(b,p)): err.append(("organe manquant",o)); continue
    d=L(p); g=d["groupes"]
    if len(g)!=10: err.append(("groupes",o,len(g)))
    for x in g:
        ng+=1
        if x.get("aucune"):
            naucune+=1
            if not x.get("raison","").strip(): err.append(("raison vide",o,x["code"]))
        elif not x["pathologies"]: err.append(("groupe vide",o,x["code"]))
        for pa in x["pathologies"]:
            npat+=1
            q=f"pathologies/{pa['id']}.json"
            if not os.path.exists(os.path.join(b,q)): err.append(("patho manquante",pa["id"])); continue
            for m in L(q)["onglets"]["medicaments"]:
                if m["dci"] not in meds: err.append(("dci",pa["id"],m["dci"]))
print(ng,naucune,npat,len(err)); print(err[:30])
