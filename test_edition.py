import edith_app as n,threading,urllib.request as u,tempfile,sqlite3,json
s=n.ThreadingHTTPServer(('127.0.0.1',0),n.Local);s.host='127.0.0.1:'+str(s.server_port)
threading.Thread(target=s.serve_forever,daemon=True).start()
url='http://'+s.host
assert u.urlopen(url).read()==open('edith_app.html','rb').read()
def send(op,**kw):
 d=json.load(u.urlopen(u.Request(url+'/api',json.dumps(dict(op=op,**kw)).encode(),headers={'X-Edith':n.token,'Origin':url})))
 assert 'ok' in d,d
 return d['ok']
with tempfile.TemporaryDirectory() as t:
 n.BASE=n.Path(t)
 n.prepare()
 n.prepare()
 assert not send('init')['name']
 person=send("edit",key="Name",value="Test user")[0]
 n.prepare()
 assert send("init")["name"]=="Test user"
 send("edit",old=person)
 a=send('init')
 assert a['cfg']
 assert len(send('stats'))==3
 send('settings',cfg=a['cfg'])
 r=send('edit',key='food',value='pizza')
 assert 'pizza' in n.memories()
 send('edit',old=r[0])
 assert not send('facts')
 n.reply=lambda *a:'yes'
 assert send('ask',id='abc',text='ok')=='yes'
 print(send('history'))
 assert send('load',id='abc')==[['ok','yes']]
 print('Passed')
 import io,base64
 from reportlab.pdfgen import canvas
 buf=io.BytesIO()
 c=canvas.Canvas(buf)
 for line in ['Geodesy uses coordinates.','Satellite imaging and sensors.']:
  c.drawString(60,720,line)
  c.showPage()
 c.save()
 print(send('import',name='notes.pdf',bytes=base64.b64encode(buf.getvalue()).decode()))
 n.local_answer=lambda task,material,q:material
 for k in ['Notes','Quiz','Plan']:
  assert 'Satellite' in send('study',kind=k,file='notes.pdf',text='')['sources']
  assert 'Page 2' in send('study',kind=k,file='notes.pdf',text='satellite')['text']
 assert send('screen',clip='hello',text='what')=='hello'
 n.urlopen=lambda *a,**kw:io.BytesIO(b'<a class="result__a" href="//duckduckgo.com/l/?uddg=https%3A%2F%2Fexample.com">Hello</a><a class="result__snippet">World</a>')
 rows=send('search',text='hello')
 assert rows[0]['url']=='https://example.com'
 assert 'World' in send('summary',text='hello',rows=rows)
 n.urlopen=lambda *a,**kw:io.BytesIO(b'<rss><channel><item><title>Earth</title><link>https://example.com</link><description>Satellite</description></item></channel></rss>')
 assert send('search',text='hi')[0]['title']=='Earth'
 assert not n.safe_link('javascript:alert(1)')
 print('New tools passed')

s.shutdown()
s.server_close()
