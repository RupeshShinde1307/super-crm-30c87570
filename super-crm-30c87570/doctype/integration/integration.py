Certainly! Below is the generated code for the `Integration` DocType based on the provided schema.

### 1. Python Controller (`integration.py`)

```python
# integration.py

from frappe.model.document import Document
import frappe

class Integration(Document):
    def validate(self):
        self.validate_integration_name()
        self.validate_api_key()

    def validate_integration_name(self):
        if not self.integration_name:
            frappe.throw("Integration Name is required.")

    def validate_api_key(self):
        if not self.api_key:
            frappe.throw("API Key is required.")

    def before_save(self):
        self.set_status()

    def set_status(self):
        if not self.status:
            self.status = "Inactive"

    def on_update(self):
        frappe.msgprint(f"Integration {self.integration_name} has been updated.")

    def on_trash(self):
        frappe.msgprint(f"Integration {self.integration_name} has been deleted.")
```

### 2. Client Script (`integration.js`)

```javascript
// integration.js

frappe.ui.form.on('Integration', {
    refresh: function(frm) {
        if (!frm.doc.status) {
            frm.set_value('status', 'Inactive');
        }
    },
    integration_name: function(frm) {
        if (!frm.doc.integration_name) {
            frappe.msgprint(__('Please enter an Integration Name.'));
        }
    },
    api_key: function(frm) {
        if (!frm.doc.api_key) {
            frappe.msgprint(__('Please enter an API Key.'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for specific server-side logic, please specify the requirements. For now, the Python controller handles basic validation and status setting.

### Explanation

- **Python Controller**: Handles server-side logic such as validation and setting default values. It includes hooks like `validate`, `before_save`, `on_update`, and `on_trash`.
- **Client Script**: Manages client-side interactions, ensuring fields are filled and providing user feedback.
- **Server Script**: Not included as no specific server-side logic was requested beyond the controller's capabilities.

This setup follows Frappe's best practices, ensuring a robust and maintainable application. If you have additional requirements or need further customization, feel free to ask!