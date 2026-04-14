# ERPNext Permissions

Record-level permission overrides for ERPNext.

## Two behaviors

### Full Restriction — Lead, Opportunity
Sales Users can **only see and edit** records they created or are assigned to.
Sales Managers and System Managers are unrestricted.

### Assignment Override — all other registered doctypes
Normal role permissions apply as configured in the Role Permission Manager.
Being assigned to a document grants read and write access on top of existing restrictions.

**Assignment Override doctypes:**
Contact, Address, ToDo, File, Project, Task, Sales Order, Delivery Note, Maintenance Visit

## Installation

```bash
bench get-app https://github.com/Mseethaler/erpnext_permissions
bench --site [your-site] install-app erpnext_permissions
```

## Adding doctypes

**Full restriction** — add to both `permission_query_conditions` and `has_permission` in `hooks.py`, pointing to `has_crm_permission`.

**Assignment override only** — add to `has_permission` in `hooks.py` only, pointing to `has_assigned_permission`.

## Adding unrestricted roles

In `permissions.py`:

```python
UNRESTRICTED_ROLES = {"Sales Manager", "System Manager", "Administrator", "Your Role"}
```

