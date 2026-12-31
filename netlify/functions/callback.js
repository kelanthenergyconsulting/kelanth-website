// Finishes the GitHub sign-in and hands the token back to the editor window.
exports.handler = async (event) => {
  const code = (event.queryStringParameters || {}).code;
  const id = process.env.GITHUB_CLIENT_ID, secret = process.env.GITHUB_CLIENT_SECRET;
  if (!code || !id || !secret) return { statusCode: 400, body: 'Missing code or server settings' };
  const r = await fetch('https://github.com/login/oauth/access_token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify({ client_id: id, client_secret: secret, code })
  });
  const d = await r.json();
  const ok = !!d.access_token;
  const msg = ok ? 'authorization:github:success:' + JSON.stringify({ token: d.access_token, provider: 'github' })
                 : 'authorization:github:error:' + JSON.stringify(d);
  const html = `<!doctype html><body><script>
(function(){function rcv(e){window.opener.postMessage(${JSON.stringify(msg)}, e.origin);window.removeEventListener('message',rcv,false);window.close();}
window.addEventListener('message',rcv,false);window.opener.postMessage('authorizing:github','*');})();
</script></body>`;
  return { statusCode: 200, headers: { 'Content-Type': 'text/html', 'Cache-Control': 'no-store' }, body: html };
};
