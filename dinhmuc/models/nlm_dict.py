# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)


class NLM_dictionary(models.Model):
    '''
            Mô hình từ điển vật liệu nhân công máy,
            Toàn bộ các thành phần hao phí cho công việc được mô tả ở đây,
    '''

    _name = 'dinhmuc.nlm.dict'
    _description = u'Từ điển vật liệu nhân công máy'
    #_order = "project_id"

    name = fields.Char (string ='Tên hao phí')
    code = fields.Char (string = 'Mã hiệu')
    code_old = fields.Char(string='Mã hiệu cũ')
    code_id = fields.Integer(string='STT mới')

    unit = fields.Char (string = 'Đơn vị')
    loai_hao_phi = fields.Selection([('VL', 'Vật liệu'),
                                    ('NC', 'Nhân công'),
                                    ('M', 'Máy thi công')], string='Loại hao phí')
    unit_price = fields.Float (string = 'Đơn giá')

    orgin_code = fields.Char (string ='Mã gốc') # sẽ loại bỏ sau khi done

    price_line_ids = fields.One2many('dinhmuc.nlm.price.line', 'name', string='Các giá') # xem lại

    he_so_cap_bac = fields.Float ('Hệ số cấp bậc (đối với nhân công)')

    description = fields.Html (string = 'Mô tả trên web')

    def create_price_for_this_labor(self):
        '''
        def này đang sai về logic nên sẽ không sử dụng
        '''
        self.ensure_one()
        if self.loai_hao_phi != 'NC':
            return
        #thong_bao_gia_nhan_cong = self.env['dinhmuc.unit.price.labor'].sudo()
        labor_group = self.name[-6:].lower()

        all_state = self.env['dinhmuc.province'].sudo().search([])

        for state in all_state:
            _logger.info("TMI DINH MUC TEST RUN 0 Run for ----- :%s " % state.name)
            #state = all_state[0]
            domain_01 = [('code_dp','=',state.code), ('labor_group_2', '=',labor_group)]

            state_unit_price_labor = self.env['dinhmuc.unit.price.labor'].sudo().search (domain_01)

            for unit_price in state_unit_price_labor:
                vals_1 = {
                    'name':self.id,
                    'unit_price': self.he_so_cap_bac*(unit_price.unit_price/1.52),
                    'period':unit_price.year_apply,
                    'state_id':state.id,
                    'zone':unit_price.zone,
                    'sub_zone':unit_price.area,
                }
                _logger.info("TMI DINH MUC TEST RUN 3 vals_1 ------- :%s " % vals_1)
                # nlm_price_line_obj = self.env['dinhmuc.nlm.price.line'].sudo().create (vals_1)
                # if nlm_price_line_obj:
                #     self.write ({'price_line_ids':[4,nlm_price_line_obj.id]})
                # _logger.info("TMI DINH MUC TEST RUN 3 nlm_price_line_obj ------- :%s " % nlm_price_line_obj)


        #_logger.info("TMI DINH MUC TEST RUN 1 state_unit_price_labor ------- :%s " % state_unit_price_labor)
        #_logger.info("TMI DINH MUC TEST RUN 2 domain_01 ------- :%s " % domain_01)

        #Quét qua toàn bộ các tỉnh để lấy thông tin

    def arrange_zone_id_for_price_line(self):
        self.ensure_one()
        if self.loai_hao_phi not in  ['NC','M']:
            return
        if self.price_line_ids:
            for line in self.price_line_ids:
                if not line.zone_id:
                    check_string = str(line.zone)+'-'+str(line.sub_zone)
                    domain_sub_zone = [('province_id', '=',line.state_id.id), ('tech_zone', '=',check_string)]
                    zone_unit_price = self.env['dinhmuc.zone.unit.price'].search(domain_sub_zone, limit =1)
                    if zone_unit_price:
                        line.write ({'zone_id':zone_unit_price.id })
                    #_logger.info("TMI DINH MUC TEST ---- zone_unit_price ------- :%s " % zone_unit_price)


                #line.state_id



class NLM_price_line(models.Model):
    '''
    Mô hình các dòng giá vật liệu, nhân công, ca máy,
    Phụ thuộc vào các yếu tố:
    - Thời điểm
    - Hãng sản xuất
    - Địa phương
    - Thông số kỹ thuật
    - ...
    - ------------------------------Tìm kiếm đơn giá chỉ trên bảng này????
    '''
    _name = 'dinhmuc.nlm.price.line'
    _description = u'Dòng giá vật liệu nhân công máy'

    name = fields.Many2one('dinhmuc.nlm.dict', string ='Vật liêu / Nhân công / Máy', index = True)
    unit_price = fields.Float(string='Đơn giá')
    period = fields.Char(string='Thời điểm', index = True, default = '2025')
    branch = fields.Many2one ('dinhmuc.branch', string = 'Nhãn hiệu')
    state_id = fields.Many2one('dinhmuc.province', string='Địa phương', index = True)
    tech_parameter = fields.Char ("Thông số kỹ thuật")
    zone = fields.Integer(string = 'Vùng')          # Sử dụng cho đơn giá nhân công và máy
    sub_zone = fields.Integer(string='Khu vực')     # Sử dụng cho đơn giá nhân công và máy

    zone_id = fields.Many2one('dinhmuc.zone.unit.price', string ='zone_id')


    @api.depends('period', 'state_id', 'zone', 'sub_zone')
    def _calc_note(self):
        for rec in self:
            if rec.period or rec.state_id:
                if rec.zone:
                    rec.note =  (rec.state_id.name or '')+' - Thời gian: '+(rec.period or '') + ' - Vùng ' + str(rec.zone)
                    if rec.sub_zone:
                        rec.note =  (rec.state_id.name or '') + ' - Thời gian: ' + ( rec.period or '') + ' - Vùng ' + str(rec.zone) + '- KV ' + str(rec.sub_zone)
                else:
                    rec.note =  (rec.state_id.name or '') + ' - Thời gian: ' + (rec.period or '')
    note = fields.Char (string ='Ghi chú', compute = '_calc_note', store = True)

