from odoo import models
from lxml import etree

class AccountMove(models.Model):
    _inherit = 'account.move'

    def _l10n_mx_edi_create_cfdi(self):
        cfdi = super()._l10n_mx_edi_create_cfdi()
        if not cfdi:
            return cfdi

        if not self.partner_id.x_addenda_sanmina:
            return cfdi

        tree = etree.fromstring(cfdi)
        comprobante = tree

        addenda = etree.SubElement(
            comprobante,
            "{http://www.sat.gob.mx/cfd/3}Addenda"
        )

        ns = {
            "SANMINA": "https://webapps2.sanmina-sci.com/partners-access",
            "xsi": "http://www.w3.org/2001/XMLSchema-instance"
        }

        ap = etree.SubElement(
            addenda,
            "{https://webapps2.sanmina-sci.com/partners-access}AP",
            nsmap={
                'SANMINA': ns["SANMINA"],
                'xsi': ns["xsi"]
            }
        )

        ap.set(
            "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation",
            "https://webapps2.sanmina-sci.com/partners-access "
            "https://webapps2.sanmina-sci.com/partners-access/addenda-sanmina.xsd"
        )

        ap.set("PONumber", self.ref or "")
        ap.set("email", "admin_gdpa@maderasguadalupana.com")
        ap.set("LegalEntityName", self.partner_id.commercial_partner_id.name or "")
        ap.set("CustomerCode", self.commercial_partner_id.ref or "")
        ap.set("Currency", self.currency_id.name or "")

        try:
            ap.set("ExchangeRate", "%.6f" % round(1 / self.currency_id.rate, 6))
        except:
            ap.set("ExchangeRate", "1.000000")

        ap.set("InternalInvoiceNumber", self.name or "")

        return etree.tostring(
            tree,
            pretty_print=True,
            encoding='UTF-8',
            xml_declaration=True,
        )
