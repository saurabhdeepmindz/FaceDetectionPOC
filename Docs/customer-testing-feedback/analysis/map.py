import re,json,os
U='x/u/xl/'
out={}
for sh,dr in (('Enrollment - Errors','drawing2'),('Search - Errors','drawing3')):
    rels=dict(re.findall(r'Id="(rId\d+)"[^>]*Target="\.\./media/([^"]+)"',open(U+f'drawings/_rels/{dr}.xml.rels').read()))
    rels.update({a:b for b,a in re.findall(r'Target="\.\./media/([^"]+)"[^>]*Id="(rId\d+)"',open(U+f'drawings/_rels/{dr}.xml.rels').read())})
    x=open(U+f'drawings/{dr}.xml',encoding='utf8').read()
    res=[]
    for a in re.findall(r'<xdr:(?:oneCellAnchor|twoCellAnchor|absoluteAnchor).*?</xdr:(?:oneCellAnchor|twoCellAnchor|absoluteAnchor)>',x,re.S):
        c=re.search(r'<xdr:col>(\d+)</xdr:col>.*?<xdr:row>(\d+)</xdr:row>',a,re.S)
        e=re.search(r'r:embed="(rId\d+)"',a)
        if c and e: res.append((int(c.group(2))+1,int(c.group(1)),rels[e.group(1)]))
    out[sh]=res; print(sh,len(res),res[:3])
json.dump(out,open('map.json','w'))
