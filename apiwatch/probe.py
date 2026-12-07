import json,time
from urllib.request import Request,build_opener,HTTPRedirectHandler
from urllib.error import HTTPError,URLError
from urllib.parse import urlsplit

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

def probe(config):
    url=config['url']
    u=urlsplit(url)
    if u.scheme not in ('http','https') or not u.hostname or u.username or u.password:
        raise ValueError('Expected HTTP(S) URL without credentials')
    timeout=float(config.get('timeout',5))
    if not 0<timeout<=60:
        raise ValueError('Timeout must be between 0 and 60')
    start=time.monotonic()
    status=None;error=None
    try:
        try:
            response=build_opener(NoRedirect()).open(Request(url,headers={'User-Agent':'APIWatch/0.1'}),timeout=timeout)
        except HTTPError as exc:
            response=exc
        with response as r:
            status=r.status
            if status!=config.get('status',200):
                error='Unexpected HTTP status'
            elif 'json_key' in config:
                raw=r.read(1000001)
                if len(raw)>1000000:
                    raise ValueError('Response too large')
                data=json.loads(raw)
                if not isinstance(data,dict) or config['json_key'] not in data:
                    error='JSON assertion failed'
                elif 'json_value' in config and data[config['json_key']]!=config['json_value']:
                    error='JSON assertion failed'
    except (OSError,URLError,ValueError) as e:
        error=type(e).__name__
    return {'name':config.get('name',u.hostname),'status':status,'ms':round((time.monotonic()-start)*1000,1),'ok':error is None,'error':error}
