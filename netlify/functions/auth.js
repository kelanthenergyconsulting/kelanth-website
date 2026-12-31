// Starts the GitHub sign-in for the /admin editor.
exports.handler = async (event) => {
  const id = process.env.GITHUB_CLIENT_ID;
  if (!id) return { statusCode: 500, body: 'GITHUB_CLIENT_ID is not set' };
  const host = event.headers['x-forwarded-host'] || event.headers.host;
  const redirect = `https://${host}/api/callback`;
  const state = Math.random().toString(36).slice(2);
  const url = `https://github.com/login/oauth/authorize?client_id=${id}&redirect_uri=${encodeURIComponent(redirect)}&scope=repo&state=${state}`;
  return { statusCode: 302, headers: { Location: url, 'Cache-Control': 'no-store' } };
};
