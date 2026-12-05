// Copyright (c) 2026, Abhinav Pandey and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Booking", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on("Booking", {

    refresh(frm) {
        frm.set_df_property("total_amount", "read_only", 1);
        calculate_total(frm);
    },

    duration_hours(frm) {
        calculate_total(frm);
    },

    hourly_rate(frm) {
        calculate_total(frm);
    }

});

function calculate_total(frm) {
    let duration = flt(frm.doc.duration_hours);
    let rate = flt(frm.doc.hourly_rate);

    frm.set_value("total_amount", duration * rate);
}
