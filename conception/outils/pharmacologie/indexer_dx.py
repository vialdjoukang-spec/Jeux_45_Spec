import json,os,re,sys
M=r'C:\Users\viald\OneDrive\Documents\1_Master_EFMH_Situations_Starting_Point'
out=[]
for root,dirs,files in os.walk(M):
    dirs[:]=[d for d in dirs if not re.search('qcm|pratique',d,re.I)]
    if not os.path.basename(root).startswith('json_'): continue
    for f in files:
        if re.match(r'DX\.\d+\.json$',f):
            try:
                m=json.load(open(os.path.join(root,f),encoding='utf8'))['meta']
            except Exception as e: continue
            out.append({'ssp':m.get('code_profiles'),'fiche':f[:-5],'titre':m.get('titre'),'cim':m.get('cim'),'ssp_nom':m.get('nom_francais')})
json.dump(out,open(sys.argv[1],'w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(out))
