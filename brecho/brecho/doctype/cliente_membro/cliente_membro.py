# Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
# For license information, please see license.txt
import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus
from frappe.utils import add_days, today  # Adicione 'today' no import


class ClienteMembro(Document):
    # check before submitting this document
    def before_submit(self):
        # Primeiro calcular a data de expiração
        periodo_dos_membros = frappe.db.get_single_value("Permissoes Brecho", "periodo_dos_membros")
        self.data_de_expiracao = add_days(self.data_de_entrada, periodo_dos_membros or 30)
        
        # Depois verificar se existe membresia ativa
        if frappe.db.exists(
            "Cliente Membro",
            {
                "cliente_membro": self.cliente_membro,
                "docstatus": DocStatus.submitted(),
                "data_de_expiracao": [">=", today()] 
            },
        ):
            frappe.throw("There is an active membership for this member")