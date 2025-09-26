# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools
from odoo.addons.http_routing.models.ir_http import slug, unslug

import logging
_logger = logging.getLogger(__name__)


class Works_dictionary_category(models.Model):
    '''
            Mô hình Tập định mức,
            Tập định gồm tên, lĩnh vực quyết định ban hành, thời gian áp dụng được mô tả ở đây,
    '''
    _inherit = ['mail.thread', 'website.seo.metadata', 'website.published.multi.mixin',
                'website.cover_properties.mixin', 'website.searchable.mixin']
    _name = 'dinhmuc.work.dict.categ'
    _description = u'Tập định mức'
    name = fields.Char(string='Tên tập định mức')
    code = fields.Char(string='Mã hiệu')
    tt_banhanh = fields.Char(string='Thông tư ban hành')
    year_apply = fields.Char(string='Năm áp dụng')
    show_on_search = fields.Boolean(string='Hiển thị trong khung tìm kiểm', default = True)
    chuong_ids = fields.One2many('dinhmuc.work.section', 'work_category', string='Các chương của định mức')
    description = fields.Html(string='Mô tả trên web')

    def _compute_website_url(self):
        super(Works_dictionary_category, self)._compute_website_url()
        for norm_files in self:
            norm_files.website_url = "/tap-dinh-muc/%s" % (slug(norm_files))
    def get_works_total(self):
        self.ensure_one()
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        work_dicts = dinhmuc_work_dict_model.search([('work_dict_categ_id', '=', self.id)])
        return len(work_dicts)


    def ghep_dinh_muc(self):
        self.ensure_one()
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        domain = [('work_dict_categ_id', '=', self.id),('related_norm_work', '=', False) ]

        works_dict = dinhmuc_work_dict_model.search(domain, limit =500)

        if works_dict:
            for work_dict in works_dict:
                _logger.info("TMI DINH MUC TEST RUN 0 work_dict ------- : %s" % work_dict)

                domain_2 = [('cot_b','=',work_dict.norm_code), ('has_import', '=', False)]

                lines = self.env['dinhmuc.orgin.norm.work'].sudo().search (domain_2)
                _logger.info("TMI DINH MUC TEST RUN 1 lines ------- : %s" % lines)
                if lines:
                    normal_work = self.env['dinhmuc.norm.work'].sudo().create({
                        'work_dict_id': work_dict.id,
                         })
                    _logger.info("TMI DINH MUC TEST RUN 2 normal_work ------- : %s" % normal_work)
                    if normal_work:
                        for line in lines:

                            domain_vnm= [('code','=',line.cot_d)]
                            vnm = self.env['dinhmuc.nlm.dict'].sudo().search (domain_vnm, limit = 1)
                            _logger.info("TMI DINH MUC TEST RUN 3 vnm ------- : %s" % vnm)

                            if vnm:

                                norm_work_line_vals = {
                                    'normal_work_id':normal_work.id,
                                    'hao_phi':vnm.id,
                                    'value': line.cot_g,
                                }
                                norm_work_line = self.env['dinhmuc.norm.work.line'].sudo().create(norm_work_line_vals)
                                if norm_work_line:
                                    normal_work.sudo().write ({'norm_work_line_ids':[(4,norm_work_line.id)]})
                            line.sudo().write({'has_import': True})
                            work_dict.sudo().write ({'related_norm_work':normal_work.id})
                _logger.info("TMI DINH MUC TEST RUN 4 work_dict has add norm ------- : %s" % work_dict)


                            #Khá lằng nhằng cần khoảng 2 hours để hoàn thiện đoan code này (6/5/24)
                            #Cần tạo 1 record dinhmuc.norm.work.line trong đó hao phí lấy theo line, VL, NC, Máy ghep M2O với Từ điển vật tư, nhân công, máy
    '''
    Không dùng def fix_dm12_sc(self):
    '''
    def fix_dm12_sc(self):
        self.ensure_one()
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        domain = [('work_dict_categ_name', '=', '12-BXD - SC')]
        work_dicts = dinhmuc_work_dict_model.search (domain, limit =2000)
        for work in work_dicts:
            work.sudo().write({'related_norm_work':False})



class Works_Section_category(models.Model):
    '''
            Mô hình Chương của định mức,
            Tên chương, thuộc định mức nào? mô tả, cc lưu ý của chương,
    '''
    _name = 'dinhmuc.work.section'

    _description = u'Chương mục công việc'
    _inherit = ['mail.thread', 'website.seo.metadata', 'website.published.multi.mixin',
                'website.cover_properties.mixin', 'website.searchable.mixin']
    _order = "sequence,id"
    def _compute_website_url(self):
        super(Works_Section_category, self)._compute_website_url()
        for norm_files in self:
            norm_files.website_url = "/chuong-dinh-muc/%s" % (slug(norm_files))
    name = fields.Char ('Tên chương')

    name_2 = fields.Char('Chương viết tắt')

    work_category = fields.Many2one ('dinhmuc.work.dict.categ', string = 'Thuộc tập định mức')

    description = fields.Html (string = "Mô tả, lưu ý của chương")
    sequence = fields.Integer(string='Thứ tự', default=10)
    total_works = fields.Integer(string='Tổng số công việc', readonly=True)

    def add_get_total_works(self):
        self.ensure_one()
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        work_dicts = dinhmuc_work_dict_model.search([('work_dict_section_id', '=', self.id)])
        self.total_works = len(work_dicts)
    '''
    Thêm từ section_id cho từ điển công việc
    '''
    def add_section_id(self):
        self.ensure_one()
        text_to_find = self.name_2
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        work_dicts = dinhmuc_work_dict_model.search([])
        #logger.info("TMI DINH MUC TEST RUN 0 text_to_find ------- : %s" % text_to_find)
        #self.total_works = len(work_dicts)
        for work_dict in work_dicts:
            #_logger.info("TMI DINH MUC TEST RUN 0 work_dict.chuong ------- : %s" % work_dict.chuong)
            if work_dict.chuong:
                if text_to_find in work_dict.chuong and work_dict.chuong != False:
                    work_dict.work_dict_section_id = self.id



class Works_dictionary(models.Model):
    '''
            Mô hình từ điển công việc,
            Toàn bộ các công việc của tất cả các định mức được mô tả ở đây,
    '''
    #_inherit = ['mail.thread', 'ir.needaction_mixin']

    _name = 'dinhmuc.work.dict'
    _description = u'Từ điển công việc'
    #_order = "project_id"

    work_dict_categ_id = fields.Many2one ('dinhmuc.work.dict.categ',string = 'Tập định mức', index = True)
    name = fields.Char (string ='Tên công việc')
    norm_code = fields.Char (string = 'Mã hiệu tiêu chuẩn')
    unit = fields.Char (string = 'Đơn vị')
    related_norm_work = fields.Many2one('dinhmuc.norm.work',
                                        string = 'Định mức công việc tương ứng',
                                        help='Là định mức công việc tương ứng với công việc mô tả trong từ điển định mức này. '
                                             'Mỗi công việc trong từ điển công việc có 1 định mức tương ứng ')

    description = fields.Html (string = 'Mô tả công việc')
    note = fields.Html (string = 'Ghi chú của công việc')

    word_to_findout = fields.Text(string = 'Từ khóa tìm kiếm')
    work_dict_categ_name = fields.Char (string = 'Thuộc tập định mức', index = True)

    chuong = fields.Char (string = 'Thuộc chương', index = True) #????

    sub_chuong = fields.Char(string='Thuộc cấp nhỏ hơn chương')
    has_get_work_dict_categ_id = fields.Boolean (string = 'Đã thêm danh mục định mức', default = False)

    work_dict_section_id = fields.Many2one ('dinhmuc.work.section', string = 'Thuộc chương')

    #work_dict_related = fields.Many2many('dinhmuc.work.dict', string = 'Các công việc liên quan')

    lookup_count = fields.Integer(string='Số lần tra cứu', default=0)

    def xoa_dm_1776(self):
        self.ensure_one()
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        domain = [('work_dict_categ_name', '=', 'dm0258')]
        work_dicts = dinhmuc_work_dict_model.search (domain, limit =2000)
        for work in work_dicts:
            work.unlink()



    def get_work_dict_categ_id_4_one(self):
        domain = [('code','=',self.work_dict_categ_name)]
        dinhmuc_work_dict_categ = self.env['dinhmuc.work.dict.categ'].sudo().search (domain, limit = 1)
        if dinhmuc_work_dict_categ:
            self.work_dict_categ_id = dinhmuc_work_dict_categ.id
            self.has_get_work_dict_categ_id = True

    def get_work_dict_categ_id_4_all(self):
        self.ensure_one()
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        works_s = dinhmuc_work_dict_model.search ([('has_get_work_dict_categ_id','=',False)], limit = 1000)
        for works in works_s:
            works.get_work_dict_categ_id_4_one()

    '''
    Thêm từ khóa tình kiếm cho từ điển công việc
    '''
    def add_word_to_findout(self):
        self.ensure_one()
        text_to_find = 'Lắp đặt dây'
        text_to_change = 'kéo rải dây dẫn điện, kéo dây dẫn điện, rải dây dẫn điện'

        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        work_dicts = dinhmuc_work_dict_model.search([])
        #_logger.info("DINHMUC ------- total works dict: %s" % len(work_dicts))
        for work_dict in work_dicts:
            if text_to_find in work_dict.name and text_to_change not in work_dict.word_to_findout:
                work_dict.word_to_findout += ', ' + text_to_change
                _logger.info("DINHMUC ------- work_word_to_findoutdict: %s" % work_dict.word_to_findout)

    '''
    Reset lại name_2 cho từ điển công việc: Đúng theo 2 ký tự đầu tiên của norm_code
    '''

    def reset_name_2(self):
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        work_dicts = dinhmuc_work_dict_model.search([])
        for work_dict in work_dicts:
            if work_dict.norm_code:
                work_dict.chuong = work_dict.norm_code[:2]

    def remove_wrong_material(self):
        '''
        Xóa các công việc không có dữ liệu hao phí
        Thêm nút tại work dict model
        '''
        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        dinhmuc_work_dict_categ_model = self.env['dinhmuc.work.dict.categ'].sudo()
        domain_categ = [('code', '=', 'XDCT BCVT 2020')]
        dinhmuc_work_dict_categ = dinhmuc_work_dict_categ_model.search(domain_categ, limit=1)
        if dinhmuc_work_dict_categ:
            work_dicts = dinhmuc_work_dict_model.search([('work_dict_categ_id', '=', dinhmuc_work_dict_categ.id)])
            for work_dict in work_dicts:
                if work_dict.related_norm_work:
                    if work_dict.related_norm_work.norm_work_line_ids:
                        for line in work_dict.related_norm_work.norm_work_line_ids:
                            if not line.value and line.hao_phi.name == 'Dây điện Cu/PVC/PVC-2x1,5 mm2':
                                work_dict.related_norm_work.norm_work_line_ids = [(3, line.id)] #Xóa liên kết với line






    def hieu_chinh_note_and(self):
        string_before = '<p>Ghi chú mục 22.070220.00</p>'
        string_after = '<p>Bảng định mức trên tính cho vật liệu phụ là “mỡ bôi trơn”, nếu dùng “dầu bôi trơn” thì tính theo bảng dưới đây:</p><table class="table table-bordered" style="width: 1091.75px;"><tbody><tr><td style="width: 265.5px;"><p><strong style="font-weight: 600">Loại vật liệu</strong></p></td><td style="width: 249px;"><p><strong style="font-weight: 600">Đơn vị</strong></p></td><td style="width: 265px;"><p><strong style="font-weight: 600">Loại cáp</strong></p></td></tr><tr><td style="width: 311.25px;"><p><strong style="font-weight: 600">≤ 1200 x 2</strong></p></td><td style="width: 311.25px;"><p><strong style="font-weight: 600">≤ 2000 x 2</strong></p></td></tr><tr><td style="width: 311.25px;"><p>- Dầu bôi trơn</p></td><td style="width: 311.25px;"><p>lít</p></td><td style="width: 311.25px;"><p>5</p></td><td style="width: 311.25px;"><p>10</p></td></tr></tbody></table><p>&nbsp;<br></p>'

        dinhmuc_work_dict_model = self.env['dinhmuc.work.dict'].sudo()
        work_dicts = dinhmuc_work_dict_model.search([('note', 'ilike', string_before)])
        for work_dict in work_dicts:
            work_dict.note = string_after





