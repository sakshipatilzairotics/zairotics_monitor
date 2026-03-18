from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def get_query_params(url):
    parsed = urlparse(url)
    return parse_qs(parsed.query)

def add_query_param(url, key, value):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    params[key] = value

    new_query = urlencode(params, doseq=True)
    return urlunparse(parsed._replace(query=new_query))