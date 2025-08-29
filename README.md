
# MITM Proxy Request Logger

A simple Python script to intercept and log HTTP/HTTPS requests using `mitmproxy`.

---

## **Setup**

1. Install `mitmproxy`:

```bash
# Using Homebrew (macOS)
brew install mitmproxy

# Or using pip
pip install --user mitmproxy
```

2. Start `mitmproxy` with the script:

```bash
mitmproxy -s intercept_https.py --listen-port 8080
```

3. Configure your browser to use `localhost:8080` as a proxy:

   * Chrome/Edge/Safari: system proxy
   * Firefox: manual proxy configuration

4. For HTTPS interception, install the mitmproxy CA certificate from [http://mitm.it](http://mitm.it).

---

## **Usage**

* The script logs request URL, method, headers, and response status.
* You can access or modify specific headers:

```python
user_agent = flow.request.headers.get("User-Agent")
flow.request.headers["X-Test"] = "12345"
```

---

## **Stopping the Proxy**

* Kill mitmproxy with `Ctrl+C`.
* Remove the mitmproxy CA certificate from your browser to restore normal HTTPS behavior.

---

## **Notes**

* Works for both browser and terminal clients like `curl`.
* For HTTP-only testing, installing the CA certificate is not required.
* Be careful when intercepting HTTPS — MITM certificates can expose sensitive traffic if misused.

---

