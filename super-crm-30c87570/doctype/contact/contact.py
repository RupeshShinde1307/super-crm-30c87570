Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Contact" in the "Contact Management" module.

### Python Controller (`contact.py`)

```python
# contact.py

from frappe.model.document import Document
import frappe
from frappe import _

class Contact(Document):
    def validate(self):
        self.validate_email()
        self.validate_phone()

    def validate_email(self):
        if self.email and not frappe.utils.validate_email_address(self.email):
            frappe.throw(_("Please enter a valid email address."))

    def validate_phone(self):
        if self.phone and not self.phone.isdigit():
            frappe.throw(_("Phone number should only contain digits."))

    def before_save(self):
        self.full_name = f"{self.first_name} {self.last_name}".strip()

    def on_update(self):
        if self.imported:
            frappe.msgprint(_("This contact was imported."))

    def on_trash(self):
        frappe.msgprint(_("Contact {0} has been deleted.").format(self.full_name))
```

### Client Script (`contact.js`)

```javascript
// contact.js

frappe.ui.form.on('Contact', {
    refresh: function(frm) {
        if (frm.doc.imported) {
            frm.set_df_property('imported', 'read_only', 1);
        }
    },
    first_name: function(frm) {
        frm.trigger('set_full_name');
    },
    last_name: function(frm) {
        frm.trigger('set_full_name');
    },
    set_full_name: function(frm) {
        if (frm.doc.first_name || frm.doc.last_name) {
            frm.set_value('full_name', `${frm.doc.first_name || ''} ${frm.doc.last_name || ''}`.trim());
        }
    }
});
```

### Server Script (Optional)

If you need a server script for specific server-side logic, you can define it as follows:

```python
# server_script.py

import frappe

@frappe.whitelist()
def get_contact_by_email(email):
    contact = frappe.get_all('Contact', filters={'email': email}, fields=['name', 'first_name', 'last_name', 'phone', 'segment'])
    if not contact:
        frappe.throw(_("No contact found with the given email address."))
    return contact[0]
```

### Explanation

- **Python Controller (`contact.py`)**: This file contains the server-side logic for the Contact DocType. It includes validation for email and phone fields, and hooks for document lifecycle events like `before_save`, `on_update`, and `on_trash`.

- **Client Script (`contact.js`)**: This script handles client-side logic, such as setting the full name dynamically and making the "Imported" field read-only if it is checked.

- **Server Script (Optional)**: This script provides a whitelisted method to fetch a contact by email, which can be called from the client-side or other server-side scripts.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application.