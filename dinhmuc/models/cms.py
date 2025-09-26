# -*- coding: utf-8 -*-

from datetime import datetime
import random
import json

from odoo import api, models, fields, _
from odoo.addons.http_routing.models.ir_http import slug, unslug
from odoo.tools.translate import html_translate
from odoo.tools import html2plaintext


class Dinhmuc_CMS(models.Model):

    _name = 'dinhmuc.cms'
    _description = 'Nội dung thông báo, tiêu chuẩn, quy định'
    _inherit = ['mail.thread', 'website.seo.metadata', 'website.published.multi.mixin',
                'website.cover_properties.mixin', 'website.searchable.mixin']
    _order = 'id DESC'
    _mail_post_access = 'read'

    def _compute_website_url(self):
        super(Dinhmuc_CMS, self)._compute_website_url()
        for cms in self:
            if self.type == 'standard':
                cms.website_url = "/tieu-chuan/%s" % (slug(cms))
            elif self.type == 'lib':
                cms.website_url = "/thu-vien/%s" % (slug(cms))
            elif self.type == 'announ':
                cms.website_url = "/thong-bao-gia/%s" % (slug(cms))
    type = fields.Selection([
        ('standard', 'Tiêu chuẩn'),
        ('lib', 'thư viện'),
        ('announ', 'Thông báo'),
        ], string='Loại', default='standard')

    name = fields.Char('Tên CMS', required=True, translate=True)
    subtitle = fields.Char('Tiêu đề nhỏ', translate=True)
    content = fields.Html('Content', translate=html_translate, sanitize=False)
    province_id = fields.Many2one('dinhmuc.province', 'Tỉnh/Thành phố phát hành', required=True)
    announce_number = fields.Char('Số thông báo')
    year = fields.Char('Năm')
    date_announce = fields.Date("Ngày công bố")
    attachment_file = fields.Many2one('ir.attachment', string='pdf đính kèm')



    cms_document_ids = fields.One2many(
        string="Documents",
        comodel_name='cms.document',
        inverse_name='res_id',
        domain=lambda self: [('res_model', '=', self._name)])
    def _compute_cms_document_count(self):
        for template in self:
            template.product_document_count = template.env['cms.document'].search_count([
                 ('res_model', '=', 'dinhmuc.cms'), ('res_id', '=', template.id)])

    cms_document_count = fields.Integer(
        string="Documents Count", compute='_compute_cms_document_count', store = True)
    publish = fields.Boolean('Publish', default=False)



class CMSDocument(models.Model):
    '''
    Văn bản kèm theo

    '''
    _name = 'cms.document'
    _description = u"Văn bản kèm theo"
    _inherits = {
        'ir.attachment': 'ir_attachment_id',
    }
    _order = 'name'

    ir_attachment_id = fields.Many2one(
        'ir.attachment',
        string="Related attachment",
        required=True,
        ondelete='cascade')

    active = fields.Boolean(default=True)


    def copy(self, default=None):
        default = default if default is not None else {}
        ir_default = default
        if ir_default:
            ir_fields = list(self.env['ir.attachment']._fields)
            ir_default = {field : default[field] for field in default if field in ir_fields}
        new_attach = self.ir_attachment_id.with_context(
            no_document=True,
            disable_product_documents_creation=True,
        ).copy(ir_default)
        return super().copy(dict(default, ir_attachment_id=new_attach.id))

    def unlink(self):
        attachments = self.ir_attachment_id
        res = super().unlink()
        return res and attachments.unlink()

class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    @api.model
    def get_pdf_url(self):
        # Tạo URL để xem file PDF
        return '/pdf/view?file_id=%s' % self.id
