async function loadMenu() {
  const list = document.querySelector('#menu-list');
  const count = document.querySelector('#item-count');
  const status = document.querySelector('#load-status');
  try {
    const response = await fetch('/api/menu.json', { headers: { Accept: 'application/json' }, cache: 'no-store' });
    if (!response.ok) throw new Error(`Menu request failed: ${response.status}`);
    const items = await response.json();
    list.innerHTML = items.map(item => `
      <article class="menu-card">
        <h3>${item.name}</h3>
        <p>${item.description}</p>
        <div class="menu-meta"><span>${item.vendor}</span><span>₹${item.price.toFixed(0)}</span></div>
      </article>`).join('');
    count.textContent = `${items.length} items`;
    status.textContent = 'Menu loaded successfully from the CampusEats demo API.';
  } catch (error) {
    count.textContent = 'Menu unavailable';
    status.textContent = error.message;
  }
}
loadMenu();
