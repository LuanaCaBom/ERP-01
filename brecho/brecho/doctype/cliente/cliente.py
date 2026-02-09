# Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Cliente(Document):
	def before_save(self):
		self.nome_completo = f'{self.nome} {self.sobrenome or ""}'