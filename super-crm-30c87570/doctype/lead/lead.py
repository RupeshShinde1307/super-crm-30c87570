Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Lead" in the "Lead Management" module.

### 1. Python Controller (`lead.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import today

class Lead(Document):
    def validate(self):
        self.validate_status()
        self.set_conversion_date()

    def validate_status(self):
        if self.status not in ['Open', 'Contacted', 'Converted', 'Lost']:
            frappe.throw(f"Invalid status: {self.status}")

    def set_conversion_date(self):
        if self.status == 'Converted' and not self.conversion_date:
            self.conversion_date = today()
        elif self.status != 'Converted':
            self.conversion_date = None
```

### 2. Client Script (`lead.js`)

```javascript
frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        frm.set_query('source', function() {
            return {
                'filters': {
                    'is_active': 1
                }
            };
        });
    },
    status: function(frm) {
        if (frm.doc.status === 'Converted' && !frm.doc.conversion_date) {
            frm.set_value('conversion_date', frappe.datetime.nowdate());
        } else if (frm.doc.status !== 'Converted') {
            frm.set_value('conversion_date', null);
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for specific server-side logic, please specify the requirements. For now, the Python controller handles the necessary server-side logic.

### Explanation

- **Python Controller (`lead.py`)**: This script includes validation for the `status` field to ensure it contains valid values. It also automatically sets the `conversion_date` when the status is changed to 'Converted'.

- **Client Script (`lead.js`)**: This script sets up a query for the `source` field to filter active sources. It also updates the `conversion_date` based on the `status` field changes.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application. If you have any additional requirements or need further customization, feel free to ask!