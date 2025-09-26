# -*- coding: utf-8 -*-
from odoo import _, api, models, fields

import logging
logging.basicConfig(level=logging.INFO)
_logger = logging.getLogger(__name__)

class Dinh_muc_branch(models.Model):

    _name = "dinhmuc.branch"
    _description = u'Nhà sản xuất'

    name = fields.Char (string ='Nhà sản xuất')

    state_id = fields.Many2one('res.country.state', string='Địa phương')
    country_id = fields.Many2one('res.country', string='Xuất xứ')

    logo = fields.Binary (string = 'Logo image', attachment = True)

    street = fields.Char(string = 'Street')
    url = fields.Char (string ='Liên kết tham khảo')





    vendor_introduce = fields.Html (string ='About Vendor')


