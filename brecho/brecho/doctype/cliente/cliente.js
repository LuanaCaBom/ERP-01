// Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Cliente", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Cliente", {
	refresh(frm) {
        frm.add_custom_button('Tornar Membro', () => {
            frappe.new_doc('Cliente Membro', {
                cliente_membro: frm.doc.name
            })
        })
        frm.add_custom_button('Adicionar Compra', () => {
            frappe.new_doc('Compra', {
                cliente: frm.doc.name
            })
        })
	},
});