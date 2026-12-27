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
    const text = document.createElement('span');
    text.textContent = session.fields.map(key => row[key]).join(' · ');
    const edit = document.createElement('button');
    edit.type = 'button';
    edit.textContent = 'Edit';
    edit.addEventListener('click', () => {
      const form = document.getElementById('recordForm');
      for (const field of session.fields) form.elements[field].value = row[field];
      form.dataset.editId = row.id;
      form.querySelector('button').textContent = 'Update';
      form.elements[session.fields[0]].focus();
    });
    const remove = document.createElement('button');
    remove.type = 'button';
    remove.textContent = 'Delete';
    remove.addEventListener('click', async () => {
      if (!confirm('Delete this record?')) return;
      try {
        await request('/api/records/'+row.id, {method:'DELETE',headers:{'X-CSRF-Token':session.csrf}});
        await refresh();
      } catch (problem) { showError(problem); }
    });
    item.append(text, edit, remove);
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
    const form = event.currentTarget;
    const editing = form.dataset.editId;
    await request('/api/records'+(editing ? '/'+editing : ''), {method:editing ? 'PUT' : 'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf}, body:JSON.stringify(Object.fromEntries(new FormData(form)))});
    form.reset(); delete form.dataset.editId; form.querySelector('button').textContent='Add'; error.textContent = ''; await refresh();
  } catch (problem) { showError(problem); }
});
document.getElementById('logout').addEventListener('click', async () => {
  try { await request('/api/logout', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf}, body:'{}'}); await start(); }
  catch (problem) { showError(problem); }
});
start();
