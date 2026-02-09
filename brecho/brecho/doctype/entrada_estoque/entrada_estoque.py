# Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class EntradaEstoque(Document):
	def before_submit(self):
		produto = frappe.get_doc("Produto", self.produto)
		produto.quantidade += self.quantidade
		if produto.quantidade > 0:
			produto.status = "Disponível"
		produto.save()

