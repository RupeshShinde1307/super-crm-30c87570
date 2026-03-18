Certainly! Below is the code for the `Report` DocType in the `super-crm-30c87570` application.

### Python Controller (`report.py`)

```python
from frappe.model.document import Document
import frappe

class Report(Document):
    def validate(self):
        self.validate_report_name()
        self.validate_report_type()
        self.validate_export_format()

    def validate_report_name(self):
        if not self.report_name:
            frappe.throw("Report Name is required.")

    def validate_report_type(self):
        valid_report_types = ["Type A", "Type B", "Type C"]  # Example types
        if self.report_type not in valid_report_types:
            frappe.throw(f"Invalid Report Type. Must be one of {', '.join(valid_report_types)}.")

    def validate_export_format(self):
        valid_export_formats = ["PDF", "Excel", "CSV"]  # Example formats
        if self.export_format not in valid_export_formats:
            frappe.throw(f"Invalid Export Format. Must be one of {', '.join(valid_export_formats)}.")
```

### Client Script (`report.js`)

```javascript
frappe.ui.form.on('Report', {
    refresh: function(frm) {
        // Custom button to generate report
        frm.add_custom_button(__('Generate Report'), function() {
            frappe.call({
                method: 'super_crm_30c87570.reporting.doctype.report.report.generate_report',
                args: {
                    report_name: frm.doc.report_name,
                    report_type: frm.doc.report_type,
                    export_format: frm.doc.export_format
                },
                callback: function(r) {
                    if (r.message) {
                        frappe.msgprint(__('Report generated successfully.'));
                    }
                }
            });
        });
    }
});
```

### Server Script (Optional)

If you need a server-side script to handle report generation, you can create a method in the `report.py` file:

```python
@frappe.whitelist()
def generate_report(report_name, report_type, export_format):
    # Logic to generate the report
    # This is a placeholder for actual report generation logic
    frappe.msgprint(f"Generating {report_type} report named '{report_name}' in {export_format} format.")
    return True
```

### Explanation

1. **Python Controller (`report.py`)**: This file contains the logic for validating the fields of the `Report` DocType. It ensures that the `report_name`, `report_type`, and `export_format` fields are filled with valid data.

2. **Client Script (`report.js`)**: This script adds a custom button to the form, allowing users to generate a report. It calls a server-side method to handle the report generation.

3. **Server Script**: The `generate_report` function is a placeholder for the actual logic to generate the report. It is called from the client script when the user clicks the "Generate Report" button.

Make sure to replace the placeholder logic with actual report generation code as per your application's requirements.