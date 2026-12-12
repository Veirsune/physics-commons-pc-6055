"""Extract only physical parameters, chain IDs, multiplicities and -log L from WC v1."""
import hashlib,zipfile,json,sys,re
import numpy as np
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
paths={k+'_'+j:'EDE/'+stage+'/'+m+'/' for k,stage in zip(['P','M'],['CMB_BAO_SNe','CMB_BAO_SNe_Mb']) for j,m in [('L','EDE'),('W','EDE_w0wa')]}
fields=['H0','Omega_m','rs_d','fraction_axion_ac','w0_fld','wa_fld','M','m_ncdm','m_ncdm_tot']
def main():
    out=Path('sources/chains');out.mkdir(exist_ok=True)
    details={};settings={};control={}

    for line in open('sources/range_hashes.txt'):
        if not line[0].isdigit():continue
        a,b,sha=line.split()
        assert hashlib.sha256((root/a).read_bytes()).hexdigest()==sha
    z=zipfile.ZipFile(root/'wc.zip')
    for key,path in paths.items():
        files=sorted([f for f in z.namelist() if f.startswith(path) and re.search(r'__\d+.txt$',f)])
        a=[];metadata=[]
        cfg=z.read(path+'log.param').decode().splitlines()
        cfg=[l.split('#',1)[0].strip() for l in cfg if l.split('#',1)[0].strip()]
        control[key]=[l.replace(",'sh0es_Mb'","") for l in cfg if not l.startswith("sh0es_Mb.")]
        settings[key]=[l for l in cfg if l.startswith(('data.experiments','sh0es_Mb.','data.parameters[','data.cosmo_arguments[')) and '/' not in l]
        assert all('/' not in l for l in settings[key])
        for i,file in enumerate(files):
            params=file.rsplit('_',1)[0][:-1]+'.paramnames'
            if params not in z.namelist():
                opt=[n for n in z.namelist() if n.startswith(path) and n.endswith('.paramnames')]
                assert len(opt)==1
                params=opt[0]
            cols=['weight','nlog']+[r.split()[0] for r in z.read(params).decode().splitlines() if r.strip()]
            keep=['weight','nlog']+[f for f in fields if f in cols]
            assert 'rs_d' in keep and ('w0_fld' in keep)==key.endswith('W')
            with z.open(file) as fp:
                v=np.loadtxt(fp,usecols=[cols.index(f) for f in keep])
            assert (v[:,0]>0).all() and np.isfinite(v).all()
            a.append(np.column_stack((np.full(len(v),i),v)))
            metadata.append(dict(member=file,crc32=hex(z.getinfo(file).CRC),lines=len(v),weight=int(v[:,0].sum()),params=params))
        cols=['id']+keep
        a=np.vstack(a)
        print(key,a.shape,cols,np.round(np.average(a,axis=0,weights=a[:,1]),4),flush=True)
        np.savez_compressed(out/(key+'.npz'),**{p:a[:,i] for i,p in enumerate(cols)})
        details[key]=metadata
    for tag in ['L','W']:
        assert control['P_'+tag]==control['M_'+tag]
    (out/'settings.json').write_text(json.dumps(settings,indent=2)+'\n')
    (out/'index.json').write_text(json.dumps(details,indent=2)+'\n')
if __name__=='__main__':main()
