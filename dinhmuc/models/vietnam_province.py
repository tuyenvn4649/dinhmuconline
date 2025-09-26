# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools
from odoo.addons.http_routing.models.ir_http import slug, unslug

import logging
_logger = logging.getLogger(__name__)


class VN_Province(models.Model):
    '''
            Mô hình địa phương cấp tỉnh VN

    '''
    _inherit = ['mail.thread', 'website.seo.metadata', 'website.published.multi.mixin',
        'website.cover_properties.mixin', 'website.searchable.mixin']
    _name = 'dinhmuc.province'
    _description = u'Tỉnh thành phố cấp trung ương'
    _order = 'id ASC'
    _mail_post_access = 'read'

    def _compute_website_url(self):
        super(VN_Province, self)._compute_website_url()
        for province in self:
            province.website_url = "/thong-bao/%s" % (slug(province))


    name = fields.Char ('Tỉnh thành phố')

    code = fields.Char ('Mã tỉnh thành phố')

    zone_unit_price_ids = fields.One2many ('dinhmuc.zone.unit.price', 'province_id', string = 'Các khu vực có đơn giá khác nhau')



class VN_District(models.Model):
    '''
            Mô hình địa phương cấp quận huyên VN
    '''

    _name = 'dinhmuc.district'
    _description = u'Cấp quận huyện'
    name = fields.Char('Tên quận huyện')

    province_code = fields.Char('Mã tỉnh thành phố')

    @api.depends ('province_code')

    def calc_province(self):
        for rec in self:
            if rec.province_code:
                province_obj = self.env['dinhmuc.province'].search([('code','=', rec.province_code)], limit =1)
                #_logger.info("TMI DINH MUC TEST RUN state.name------- state_id: %s" % province_obj)
                if province_obj:
                    rec.province_id = province_obj.id
    province_id = fields.Many2one('dinhmuc.province',string = 'Thuộc tỉnh thành phố', compute ='calc_province', store = True)

    def calc_province_all(self):
        self.ensure_one()
        district_objs = self.env['dinhmuc.district'].search([])
        for district_obj in district_objs:
            district_obj.calc_province()
class Zone_unit_price(models.Model):
    '''
    Mô hình xác định đơn giá theo khu vực.
    Mỗ tỉnh thành có thể có nhiều khu vực,
    khu vực gồm các field:
        + Name: Vùng 1, khu vực 1 (Char)
        + district_id: Liên kết đến các quận huyện áp dụng đơn giá của khu vực này.
        +tech_zone: field kỹ thuật xác định vùng và khu vực thực tế trong dòng đơn giá ...

    '''
    _name = 'dinhmuc.zone.unit.price'
    _description = u'Khu vực áp dụng đơn giá'

    name = fields.Char ('Mô tả')
    tech_zone = fields.Char (string ='Chuỗi kỹ thuật để xác định vùng và khu vực')
    province_id = fields.Many2one('dinhmuc.province', string = 'Thuộc tỉnh')
    district_ids = fields.Many2many('dinhmuc.district', domain="[('province_id','=',province_id)]", string= 'Các quận huyện áp dụng')
    note = fields.Html('Chú thích')







