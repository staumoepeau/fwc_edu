import frappe


def get_website_user_home_page(user):
	"""Keep the FWC homepage (Website Settings > Home Page) at "/".

	Frappe Suite sets `home_page = "suite"` in its hooks, and a hook home page
	beats Website Settings. This hook is checked before `home_page`, so
	returning the Website Settings value keeps "/" as it was before Suite.
	"""
	return frappe.db.get_single_value("Website Settings", "home_page") or None
