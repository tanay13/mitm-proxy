from mitmproxy import http

def request(flow: http.HTTPFlow):
    """
    This function is called for every HTTP/HTTPS request passing through the proxy.
    """ 
    # flow.request.headers["authorization"] = ""


def response(flow: http.HTTPFlow):
    """
    This function is called for every HTTP/HTTPS response.
    """

