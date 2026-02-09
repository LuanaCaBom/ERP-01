// Copyright (c) 2025, Luana de Carvalho Bomfim and contributors
// For license information, please see license.txt

frappe.ui.form.on("Produto", {
 	refresh(frm) { 
        frm.add_custom_button('Adicionar ao Estoque', () => {
            frappe.new_doc('Entrada Estoque', {
                produto: frm.doc.name
            })
        })
        frm.add_custom_button('Retirar do Estoque', () => {
            frappe.new_doc('Retirada Estoque', {
                produto: frm.doc.name
            })
        })

 	},
});
