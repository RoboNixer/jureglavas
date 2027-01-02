# reader for the CC0 MakeHuman packs (ara3d-data on npm): own code, data only
import gzip,json,struct,numpy as np
A='/tmp/hm/ara3d-data/package/assets/'
DT=dict(Uint32Array='<u4',Uint16Array='<u2',Int16Array='<i2',Int32Array='<i4',Float32Array='<f4',Uint8Array='u1',Int8Array='i1')
def load(p):
    b=gzip.decompress(open(A+p,'rb').read());n=struct.unpack('<I',b[4:8])[0];h=json.loads(b[8:8+n]);o=8+n
    return h['meta'],{a['name']:np.frombuffer(b,DT[a['type']],a['length'],o+a['offset']) for a in h['arrays']} if True else None
