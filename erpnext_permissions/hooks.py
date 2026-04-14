app_name = "erpnext_permissions"
app_title = "ERPNext Permissions"
app_publisher = "Mseethaler"
app_description = "CRM record-level permissions: Sales Users see and edit only their own or assigned records"
app_version = "0.0.1"

# --- Full Restriction ---
# Sales Users can ONLY see and edit records they created or are assigned to.
permission_query_conditions = {
    "Lead":        "erpnext_permissions.permissions.get_restricted_permission_query",
    "Opportunity": "erpnext_permissions.permissions.get_restricted_permission_query",
}

# --- Assignment Override ---
# Normal role permissions apply, but being assigned to a document grants read/write.
has_permission = {
    "Lead":              "erpnext_permissions.permissions.has_crm_permission",
    "Opportunity":       "erpnext_permissions.permissions.has_crm_permission",
    "Contact":           "erpnext_permissions.permissions.has_assigned_permission",
    "Address":           "erpnext_permissions.permissions.has_assigned_permission",
    "ToDo":              "erpnext_permissions.permissions.has_assigned_permission",
    "File":              "erpnext_permissions.permissions.has_assigned_permission",
    "Project":           "erpnext_permissions.permissions.has_assigned_permission",
    "Task":              "erpnext_permissions.permissions.has_assigned_permission",
    "Sales Order":       "erpnext_permissions.permissions.has_assigned_permission",
    "Delivery Note":     "erpnext_permissions.permissions.has_assigned_permission",
    "Maintenance Visit": "erpnext_permissions.permissions.has_assigned_permission",
}
