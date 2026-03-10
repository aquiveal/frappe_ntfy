import frappe
from frappe.email.doctype.notification.notification import Notification

class NtfyNotification(Notification):
	def send_notification_by_channel(self, doc, context):
		if self.channel == "ntfy":
			# Pass strings/scalars only to avoid pickling errors with Document objects
			frappe.enqueue(
				"frappe_ntfy.ntfy_integrations.doctype.ntfy_topic.ntfy_topic.send_ntfy_message",
				queue="short",
				doctype=doc.doctype,
				name=doc.name,
				ntfy_topic=self.ntfy_topic,
				subject=self.subject,
				message=self.message,
				click_url=self.click_url
			)
		else:
			super().send_notification_by_channel(doc, context)
