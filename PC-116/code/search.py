import urllib.request,urllib.parse,json,concurrent.futures,sys
def search(x):
 tag,query=x
 url='https://inspirehep.net/api/literature?'+urllib.parse.urlencode(dict(q=query,sort='mostrecent',size=36,fields='titles,arxiv_eprints,abstracts,earliest_date,dois'))
 try:
  r=json.load(urllib.request.urlopen(url,timeout=25))
  out=[]
  for hit in r['hits']['hits']:
   p=hit['metadata'];out.append(dict(id=hit['id'],title=p['titles'][0]['title'],arxiv=next(iter(p.get('arxiv_eprints',[])),{}).get('value',''),date=p.get('earliest_date',''),abstract=next(iter(p.get('abstracts',[])),{}).get('value','')))
  json.dump(dict(url=url,total=r['hits']['total'],items=out),open('sources/'+tag+'.json','w'),indent=2,ensure_ascii=False)
  print(tag,r['hits']['total'], *[i['arxiv']+' '+i['title'][:77] for i in out[:6]],sep='\n')
 except Exception as e:print(tag,e)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(5) as ex:list(ex.map(search,[(p.split(':',1)[0],p.split(':',1)[1]) for p in sys.argv[1:]]))
