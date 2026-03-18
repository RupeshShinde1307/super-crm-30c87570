Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Task" in the "Task Management" module.

### Python Controller (`task.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import today

class Task(Document):
    def validate(self):
        self.validate_due_date()
        self.set_default_status()

    def validate_due_date(self):
        if self.due_date and self.due_date < today():
            frappe.throw("Due Date cannot be in the past.")

    def set_default_status(self):
        if not self.status:
            self.status = 'Open'

    def on_update(self):
        self.notify_assigned_user()

    def notify_assigned_user(self):
        if self.assigned_to:
            user = frappe.get_doc("User", self.assigned_to)
            frappe.sendmail(
                recipients=[user.email],
                subject=f"Task Assigned: {self.task_name}",
                message=f"Dear {user.full_name},<br><br>You have been assigned a new task: {self.task_name}.<br>Due Date: {self.due_date}<br>Priority: {self.priority}<br><br>Regards,<br>Task Management Team"
            )
```

### Client Script (`task.js`)

```javascript
frappe.ui.form.on('Task', {
    refresh: function(frm) {
        frm.add_custom_button(__('Mark as Completed'), function() {
            frm.set_value('status', 'Completed');
            frm.save();
        }).addClass('btn-primary');
    },
    due_date: function(frm) {
        if (frm.doc.due_date && frm.doc.due_date < frappe.datetime.get_today()) {
            frappe.msgprint(__('Due Date cannot be in the past.'));
            frm.set_value('due_date', '');
        }
    }
});
```

### Server Script (Optional)

If you need a server script for additional functionality, please specify the requirements, and I can generate that for you.

### Explanation

1. **Python Controller (`task.py`):**
   - **`validate_due_date`**: Ensures the due date is not set in the past.
   - **`set_default_status`**: Sets the default status to 'Open' if not provided.
   - **`notify_assigned_user`**: Sends an email notification to the assigned user when the task is updated.

2. **Client Script (`task.js`):**
   - Adds a custom button to mark the task as completed.
   - Validates the due date on the client side to ensure it is not in the past.

These scripts follow Frappe's best practices and utilize its API methods for common operations like validation and email notifications.