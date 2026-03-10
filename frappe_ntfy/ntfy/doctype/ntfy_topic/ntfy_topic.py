# Copyright (c) 2024, Frappe Ntfy and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.email.doctype.notification.notification import get_context
import requests

class ntfyTopic(Document):
	pass

def send_ntfy_message(doctype, name, ntfy_topic, subject, message, click_url=None):
	"""
	Background job to send ntfy notifications.
	"""
	if not ntfy_topic:
		return

	try:
		# Re-fetch document and context to ensure freshness and avoid pickling issues
		doc = frappe.get_doc(doctype, name)
		context = get_context(doc)

		ntfy_topic_doc = frappe.get_doc("ntfy Topic", ntfy_topic)
		
		if subject and "{" in subject:
			subject = frappe.render_template(subject, context)
		
		if message:
			message = frappe.render_template(message, context)
		
		headers = {}
		if subject:
			headers["Title"] = subject.encode('utf-8')
		
		if ntfy_topic_doc.auth_header:
			headers["Authorization"] = ntfy_topic_doc.get_password("auth_header")
		
		if click_url:
			if "{" in click_url:
				click_url = frappe.render_template(click_url, context)
			headers["Click"] = click_url.encode('utf-8')

		url = f"{ntfy_topic_doc.service_url}/{ntfy_topic_doc.topic_name}"
		
		response = requests.post(
			url,
			data=message.encode('utf-8') if message else b"",
			headers=headers,
			timeout=10
		)
		response.raise_for_status()
		
	except Exception:
		frappe.log_error(title="Failed to send ntfy Notification")
