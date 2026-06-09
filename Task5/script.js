const form = document.getElementById('contact-form');
const nameInput = document.getElementById('name');
const phoneInput = document.getElementById('phone');
const emailInput = document.getElementById('email');
const addressInput = document.getElementById('address');
const saveButton = document.getElementById('save-button');
const cancelButton = document.getElementById('cancel-button');
const tableBody = document.querySelector('#contacts-table tbody');
const emptyState = document.getElementById('empty-state');
const searchInput = document.getElementById('search-input');
const formTitle = document.getElementById('form-title');

let contacts = [];
let editingId = null;

const STORAGE_KEY = 'contact_manager_contacts';

function loadContacts() {
  const stored = localStorage.getItem(STORAGE_KEY);
  contacts = stored ? JSON.parse(stored) : [];
}

function saveContacts() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(contacts));
}

function renderContacts(filter = '') {
  const normalizedFilter = filter.trim().toLowerCase();
  const visibleContacts = contacts.filter(contact => {
    if (!normalizedFilter) return true;
    return (
      contact.name.toLowerCase().includes(normalizedFilter) ||
      contact.phone.toLowerCase().includes(normalizedFilter)
    );
  });

  tableBody.innerHTML = '';

  if (visibleContacts.length === 0) {
    emptyState.textContent = filter
      ? 'No contacts match your search.'
      : 'No contacts saved yet. Add a contact to get started.';
    emptyState.classList.remove('hidden');
    return;
  }

  emptyState.classList.add('hidden');

  visibleContacts.forEach(contact => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>
        <strong>${escapeHtml(contact.name)}</strong>
      </td>
      <td>${escapeHtml(contact.phone)}</td>
      <td><span class="contact-email">${escapeHtml(contact.email)}</span></td>
      <td><span class="contact-address">${escapeHtml(contact.address)}</span></td>
      <td>
        <button class="action-button" data-action="edit" data-id="${contact.id}">Edit</button>
        <button class="action-button delete" data-action="delete" data-id="${contact.id}">Delete</button>
      </td>
    `;
    tableBody.appendChild(row);
  });
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function resetForm() {
  form.reset();
  editingId = null;
  formTitle.textContent = 'Add Contact';
  saveButton.textContent = 'Save Contact';
  cancelButton.classList.add('hidden');
}

function fillForm(contact) {
  nameInput.value = contact.name;
  phoneInput.value = contact.phone;
  emailInput.value = contact.email;
  addressInput.value = contact.address;
}

function addContact(contact) {
  contacts.push(contact);
  saveContacts();
  renderContacts(searchInput.value);
}

function updateContact(updated) {
  contacts = contacts.map(contact => (contact.id === updated.id ? updated : contact));
  saveContacts();
  renderContacts(searchInput.value);
}

function removeContact(contactId) {
  contacts = contacts.filter(contact => contact.id !== contactId);
  saveContacts();
  renderContacts(searchInput.value);
}

function handleFormSubmit(event) {
  event.preventDefault();
  const name = nameInput.value.trim();
  const phone = phoneInput.value.trim();
  const email = emailInput.value.trim();
  const address = addressInput.value.trim();

  if (!name || !phone) {
    alert('Please enter both name and phone number.');
    return;
  }

  const contactData = {
    id: editingId || `contact-${Date.now()}`,
    name,
    phone,
    email,
    address,
  };

  if (editingId) {
    updateContact(contactData);
  } else {
    addContact(contactData);
  }

  resetForm();
}

function handleTableClick(event) {
  const button = event.target.closest('button');
  if (!button) return;

  const action = button.dataset.action;
  const contactId = button.dataset.id;
  const contact = contacts.find(item => item.id === contactId);
  if (!contact) return;

  if (action === 'edit') {
    editingId = contact.id;
    fillForm(contact);
    formTitle.textContent = 'Update Contact';
    saveButton.textContent = 'Update Contact';
    cancelButton.classList.remove('hidden');
    nameInput.focus();
  }

  if (action === 'delete') {
    const confirmed = confirm(`Delete contact \"${contact.name}\"?`);
    if (confirmed) {
      removeContact(contact.id);
      if (editingId === contact.id) {
        resetForm();
      }
    }
  }
}

function handleSearchInput() {
  renderContacts(searchInput.value);
}

cancelButton.addEventListener('click', resetForm);
form.addEventListener('submit', handleFormSubmit);
tableBody.addEventListener('click', handleTableClick);
searchInput.addEventListener('input', handleSearchInput);

loadContacts();
renderContacts();
