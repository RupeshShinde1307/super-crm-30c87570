Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Deal" in the "Sales Pipeline" module.

### Python Controller (`deal.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import flt

class Deal(Document):
    def validate(self):
        self.validate_forecast()

    def validate_forecast(self):
        if self.forecast < 0 or self.forecast > 100:
            frappe.throw("Forecast must be between 0 and 100.")

    def on_update(self):
        self.update_pipeline_status()

    def update_pipeline_status(self):
        # Example logic to update pipeline status based on stage
        if self.stage == "Closed Won":
            self.status = "Won"
        elif self.stage == "Closed Lost":
            self.status = "Lost"
        else:
            self.status = "Open"
        self.save()

@frappe.whitelist()
def get_deal_summary():
    deals = frappe.get_all('Deal', fields=['name', 'deal_name', 'stage', 'amount', 'closing_date'])
    return deals
```

### Client Script (`deal.js`)

```javascript
frappe.ui.form.on('Deal', {
    refresh: function(frm) {
        if (frm.doc.stage === 'Closed Won') {
            frm.add_custom_button(__('Create Invoice'), function() {
                frappe.msgprint(__('Invoice creation is not implemented yet.'));
            });
        }
    },
    stage: function(frm) {
        if (frm.doc.stage === 'Closed Won' || frm.doc.stage === 'Closed Lost') {
            frm.set_value('closing_date', frappe.datetime.now_date());
        }
    }
});
```

### Server Script (Optional)

If you need a server script for additional logic, you can define it as follows:

```python
# Server Script: Calculate Total Forecasted Amount
@frappe.whitelist()
def calculate_total_forecast():
    total_forecast = frappe.db.sql("""
        SELECT SUM(amount * (forecast / 100)) AS total_forecast
        FROM `tabDeal`
        WHERE stage != 'Closed Lost'
    """, as_dict=True)
    return total_forecast[0].total_forecast if total_forecast else 0
```

### Explanation

1. **Python Controller (`deal.py`):**
   - The `validate` method ensures the forecast is between 0 and 100.
   - The `on_update` method updates the pipeline status based on the stage.
   - A whitelisted function `get_deal_summary` is provided to fetch a summary of deals.

2. **Client Script (`deal.js`):**
   - Adds a custom button to create an invoice when the deal is "Closed Won".
   - Automatically sets the closing date when the stage is set to "Closed Won" or "Closed Lost".

3. **Server Script (Optional):**
   - A function to calculate the total forecasted amount for all deals that are not "Closed Lost".

These scripts follow Frappe's best practices and conventions, ensuring a robust and maintainable application.