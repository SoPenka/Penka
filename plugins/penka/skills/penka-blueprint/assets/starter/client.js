const error = document.getElementById('error');
let session;
async function request(url, options = {}) {
  const response = await fetch(url, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || 'Request failed');
  return data;
}
function showError(problem) { error.textContent = problem.message; }
async function refresh() {
  const rows = await request('/api/records');
  const list = document.getElementById('records');
  list.replaceChildren(...rows.map(row => {
    const item = document.createElement('li');
    item.textContent = session.fields.map(key => row[key]).join(' · ');
    return item;
  }));
}
async function start() {
  try {
    session = await request('/api/session');
    document.getElementById('login').hidden = true;
    document.getElementById('main').hidden = false;
    document.getElementById('label').textContent = session.kind.toUpperCase();
    const form = document.getElementById('recordForm');
    form.replaceChildren(...session.fields.map(field => {
      const label = document.createElement('label');
      label.textContent = field;
      const input = document.createElement('input');
      input.name = field;
      input.required = true;
      input.maxLength = 500;
      label.append(input);
      return label;
    }));
    const button = document.createElement('button');
    button.textContent = 'Add';
    form.append(button);
    await refresh();
  } catch { document.getElementById('login').hidden = false; document.getElementById('main').hidden = true; }
}
document.getElementById('loginForm').addEventListener('submit', async event => {
  event.preventDefault();
  try {
    await request('/api/login', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(Object.fromEntries(new FormData(event.currentTarget)))});
    event.currentTarget.reset(); error.textContent = ''; await start();
  } catch (problem) { showError(problem); }
});
document.getElementById('recordForm').addEventListener('submit', async event => {
  event.preventDefault();
  try {
    await request('/api/records', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf}, body:JSON.stringify(Object.fromEntries(new FormData(event.currentTarget)))});
    event.currentTarget.reset(); error.textContent = ''; await refresh();
  } catch (problem) { showError(problem); }
});
document.getElementById('logout').addEventListener('click', async () => {
  try { await request('/api/logout', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf}, body:'{}'}); await start(); }
  catch (problem) { showError(problem); }
});
start();
