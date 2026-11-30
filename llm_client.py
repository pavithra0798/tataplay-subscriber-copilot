import os,time

def call_llm(messages,temperature=0.0,max_tokens=300):
    """Call offline mock by default; retry rate limits up to three times."""
    import mock_llm
    live=os.getenv('LLM_MODE')=='live'
    if live:
        import requests
        post=requests.post; key=os.environ['LLM_API_KEY']
    else: post=mock_llm.post; key='offline'
    payload=dict(model='openai/gpt-4o-mini',messages=messages,temperature=temperature,max_tokens=max_tokens)
    for n in range(4):
        response=post(mock_llm.URL,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'},json=payload)
        if response.status_code==200:
            choice=response.json()['choices'][0]
            if choice['finish_reason']=='length': print('Response truncated')
            return choice['message']['content']
        if response.status_code!=429 or n==3: raise RuntimeError(f'HTTP {response.status_code}')
        time.sleep(.05*2**n)
