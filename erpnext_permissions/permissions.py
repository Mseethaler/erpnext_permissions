import json
import frappe

# Roles that bypass all restrictions imposed by this app.
UNRESTRICTED_ROLES = {"Sales Manager", "System Manager", "Administrator"}


def _user_is_unrestricted(user):
    """Return True if the user holds any role that bypasses restrictions."""
    return bool(UNRESTRICTED_ROLES & set(frappe.get_roles(user)))


def _is_assigned(doc, user):
    """Return True if user appears in the document's _assign list."""
    if not doc._assign:
        return False
    try:
        return user in json.loads(doc._assign)
    except (ValueError, TypeError):
        return False


# ---------------------------------------------------------------------------
# Full Restriction — Lead, Opportunity
# Sales Users can ONLY see records they own or are assigned to.
# ---------------------------------------------------------------------------

def get_restricted_permission_query(user):
    """
    SQL WHERE fragment for list views.
    Returning "" means no restriction (unrestricted roles).
    """
    if not user:
        user = frappe.session.user

    if _user_is_unrestricted(user):
        return ""

    escaped_user = frappe.db.escape(user)

    return f"""(
        `owner` = {escaped_user}
        OR `_assign` LIKE {frappe.db.escape('%' + user + '%')}
    )"""


def has_crm_permission(doc, user=None, ptype="read"):
    """
    Document-level permission for fully restricted doctypes (Lead, Opportunity).
    Grants access only to owner or assigned user.
    """
    if not user:
        user = frappe.session.user

    if _user_is_unrestricted(user):
        return True

    return doc.owner == user or _is_assigned(doc, user)


# ---------------------------------------------------------------------------
# Assignment Override — all other registered doctypes
# Normal role permissions apply; being assigned grants read + write on top.
# ---------------------------------------------------------------------------

def has_assigned_permission(doc, user=None, ptype="read"):
    """
    Document-level permission for assignment-override doctypes.
    If the user is assigned to the document, grant access regardless of
    other role-based restrictions. Otherwise, return None to let Frappe
    fall through to standard role permission checks.
    """
    if not user:
        user = frappe.session.user

    if _user_is_unrestricted(user):
        return True

    if _is_assigned(doc, user):
        return True

    # Returning None tells Frappe to continue with normal permission checks.
    return None
