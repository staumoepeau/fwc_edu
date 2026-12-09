import frappe


def get_website_user_home_page(user):
	"""Home page: staff go to the desk, everyone else to the FWC homepage.

	System Users (staff) land on /desk after login instead of the public
	website. Guests and Website Users keep Website Settings > Home Page at "/".

	Frappe Suite sets `home_page = "suite"` in its hooks, and a hook home page
	beats Website Settings. This hook is checked before `home_page`, so it also
	stops Suite taking over "/".
	"""
	if user != "Guest" and frappe.get_cached_value("User", user, "user_type") == "System User":
		return "desk"
	return frappe.db.get_single_value("Website Settings", "home_page") or None
