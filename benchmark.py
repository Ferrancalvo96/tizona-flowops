import tempfile, os, json, time
from fastapi.testclient import TestClient
from app import app
cases=[('Need a quote','sales'),('Pricing for a demo','sales'),('Urgent quote','sales'),('Refund requested','support'),('Product broken','support'),('Login error','support'),('Hello there','review'),('Quote and refund','review'),('Can someone call me?','review'),('Interested in a partnership','sales')]
with tempfile.TemporaryDirectory() as d:
    os.environ['DB_PATH']=d+'/bench.db';os.environ.pop('OPENAI_API_KEY',None);os.environ['FLOWOPS_KEY']='bench'
    c=TestClient(app,headers={'X-API-Key':'bench'});start=time.perf_counter(); results=[]
    for i,(message,expected) in enumerate(cases):
        r=c.post('/inquiries',json={'event_id':str(i),'message':message}).json();results.append({'message':message,'expected':expected,'actual':r['route']})
    print(json.dumps({'dataset':'synthetic, hand-authored','mode':'rules','accuracy':sum(r['expected']==r['actual'] for r in results)/len(results),'elapsed_seconds':round(time.perf_counter()-start,3),'cases':results},indent=2))
