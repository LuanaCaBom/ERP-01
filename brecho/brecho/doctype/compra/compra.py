# Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Compra(Document):
	def before_submit(self):
		self.validar_quantidade()
		# altera a quantidade do produto e seu estado se preciso
		produto = frappe.get_doc("Produto", self.produto)
		produto.quantidade -= 1
		if produto.quantidade == 0:
			produto.status = "Esgotado"
		else:
			produto.status = "Disponível"
		produto.save()
		if self.desconto != 0:
			self.total = self.valor - self.valor * float(self.desconto / 100)
		else:
			self.total = self.valor

	def validar_quantidade(self):
		produto = frappe.get_doc("Produto", self.produto)
		# o produto nao pode ser comprado se esse estiver esgotado
		if produto.status == "Esgotado":
			frappe.throw("Produto Esgotado")
