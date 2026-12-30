import json
w=json.load(open('../support-inbox-agent.json')); w['id']='testagent0000001'
g=dict(googlePalmApi=dict(id='gem1',name='gem')); sm=dict(smtp=dict(id='smtp1',name='smtp'))
for n in w['nodes']:
    p=n['parameters']
    if n['name']=='Gemini': n['credentials']=g
    if n['name']=='Sort and draft': p['batching']['delayBetweenBatches']=100; n['waitBetweenTries']=500
    if n['type'].endswith('gmailTrigger'):
        n.update(type='n8n-nodes-base.webhook',typeVersion=2,parameters=dict(httpMethod='POST',path='gm',options={}),webhookId='gm')
    if n['name']=='Tidy the email':
        for a in p['assignments']['assignments']: a['value']=a['value'].replace('$json.','$json.body.')
    if n['type'].endswith('.gmail'):
        n['type']='n8n-nodes-base.emailSend';n['typeVersion']=2.1;n['credentials']=sm;p['fromEmail']='bot@x.com'
        if p.get('operation')=='sendAndWait': p['toEmail']=p.pop('sendTo')
        elif p.get('operation')=='reply': p.pop('operation');p.update(toEmail='customer@x.com',subject='=re '+p.pop('messageId')[1:],emailFormat='text',text=p.pop('message'))
        else: p.update(toEmail=p.pop('sendTo'),emailFormat='text',text=p.pop('message'))
json.dump(w,open('test.json','w'))
json.dump([dict(id='gem1',name='gem',type='googlePalmApi',data=dict(host='http://127.0.0.1:8099',apiKey='x')),dict(id='smtp1',name='smtp',type='smtp',data=dict(user='',password='',host='127.0.0.1',port=2525,secure=False,disableStartTls=True))],open('creds.json','w'))
o=json.load(open('../support-inbox-agent.json'));o['id']='realagent0000001';json.dump(o,open('real.json','w'))
