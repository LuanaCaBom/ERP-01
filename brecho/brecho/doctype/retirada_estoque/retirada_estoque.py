# Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RetiradaEstoque(Document):
	def before_submit(self):
		produto = frappe.get_doc("Produto", self.produto)
		if produto.quantidade < self.quantidade:
			frappe.throw("Não é possível remover mais produtos do que a quantidade do estoque")
		else:
			produto.quantidade -= self.quantidade
		if produto.quantidade == 0:
			produto.status = "Esgotado"

		self.perda = produto.valor * float(self.quantidade)
		produto.save()

