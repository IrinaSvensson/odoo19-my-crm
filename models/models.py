# /usr/share/odoo-irina/my_crm/models/models.py
from odoo import models, fields, api

class MyCrmLead(models.Model):
    _name = "my.crm.lead"
    _description = "My CRM Lead"

    name = fields.Char(string="Ärende", required=True)
    contact_id = fields.Many2one(
        "res.partner",
        string="Kontakt",
        help="Koppla leadet till en kontakt",
    )
    email = fields.Char(string="E-post")
    phone = fields.Char(string="Telefon")

    stage = fields.Selection(
        [
            ("new", "Ny"),
            ("contacted", "Kontaktad"),
            ("proposal", "Offert"),
            ("won", "Vunnen"),
            ("lost", "Förlorad"),
        ],
        string="Status",
        default="new",
    )

    expected_revenue = fields.Float(string="Förväntad intäkt")
    description = fields.Text(string="Anteckningar")
    active = fields.Boolean(string="Aktiv", default=True)

    @api.onchange("contact_id")
    def _onchange_contact_id(self):
        """Fyll e-post och telefon från vald kontakt."""
        for rec in self:
            if rec.contact_id:
                rec.email = rec.contact_id.email
                rec.phone = rec.contact_id.phone
