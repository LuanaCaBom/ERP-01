# Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Produto(Document):
	def before_save(self):
		if self.quantidade > 0:
			self.status = "Disponível"
		else:
			self.status = "Esgotado"

