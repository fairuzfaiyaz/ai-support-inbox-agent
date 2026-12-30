import json,re,threading,time,http.server,email
from email import policy
from aiosmtpd.controller import Controller
E={e['subject']:e for e in json.load(open('emails.json'))}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_POST(s):
        b=s.rfile.read(int(s.headers.get('content-length',0))).decode(); d=json.loads(b)
        t=' '.join(p.get('text','') for c in d['contents'] for p in c['parts'])
        open('gemini.log','a').write(s.path+' '+b[:200000]+'\n')
        if 'MOCKFAIL' in t:
            s.send_response(400);s.end_headers();s.wfile.write(b'{"error":{"message":"boom","code":400}}');return
        sub=re.search(r'Subject: (.*)',t).group(1).strip(); e=E.get(sub)
        r=dict(category='shipping',urgency='low',can_answer_from_faq=True,confidence=.93,summary='Wants <b>info</b> & "prices"',reply='Hi there,\n\nYes, we ship to Canada: "7 to 10" days & $14.95 <ok>.\n\nThe Sunny Sprout team')
        if e:
            r['category']=e['expected_category']; 
            if e['expected_route']!='draft': r.update(can_answer_from_faq=False,reply='')
            if sub=='Germany?': r['category']='other'
            if sub=='Wholesale prices': r.update(can_answer_from_faq=True,reply='wrong')
        o=json.dumps(dict(candidates=[dict(content=dict(role='model',parts=[dict(text='```json\n'+json.dumps(dict(output=r))+'\n```')]),finishReason='STOP',index=0)],usageMetadata=dict(promptTokenCount=1,candidatesTokenCount=1,totalTokenCount=2)))
        s.send_response(200)
        if 'stream' in s.path: s.send_header('content-type','text/event-stream');s.end_headers();s.wfile.write(('data: '+o+'\n\n').encode())
        else: s.send_header('content-type','application/json');s.end_headers();s.wfile.write(o.encode())
class M:
    async def handle_DATA(s,srv,sess,env):
        m=email.message_from_bytes(env.content,policy=policy.default)
        open('mail.log','a').write(json.dumps(dict(to=env.rcpt_tos,subject=m['subject'],text=(m.get_body(('plain',)) or m).get_content() if m.get_body(('plain',)) else '',html=m.get_body(('html',)).get_content() if m.get_body(('html',)) else ''))+'\n'); return '250 OK'
Controller(M(),hostname='127.0.0.1',port=2525).start()
http.server.ThreadingHTTPServer(('127.0.0.1',8099),H).serve_forever()
