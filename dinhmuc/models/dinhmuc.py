# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)


class Normal_work(models.Model):
    '''
            Mô hình đinh mức chuẩn để tra cứu từ Database

    '''

    _name = 'dinhmuc.norm.work'
    _description = u'Định mức'

    work_dict_id = fields.Many2one ('dinhmuc.work.dict', string = 'Từ điển công việc')
    name = fields.Char (string ='Tên công việc', related = 'work_dict_id.name')
    norm_code = fields.Char(string='Mã hiệu', related = 'work_dict_id.norm_code')
    unit = fields.Char(string='Đơn vị', related =  'work_dict_id.unit')
    norm_work_line_ids = fields.One2many ('dinhmuc.norm.work.line','normal_work_id', string = 'Thành phần hao phí', copy = True)

    @api.depends('norm_work_line_ids')
    def calc_amount(self):
        for rec in self:
            if rec.norm_work_line_ids:
                for line in rec.norm_work_line_ids:
                    rec.orgin_amount_price += line.orgin_amount_price
                    rec.flex_amount_price += line.flex_amount_price


    orgin_amount_price = fields.Float(string='Thành tiền gốc', compute='calc_amount', store=True)
    flex_amount_price = fields.Float(string='Thành tiền thực tế', compute='calc_amount', store=True)


class Normal_work_line(models.Model):
    '''
            Mô hình các dòng của đinh mức,

    '''

    _name = 'dinhmuc.norm.work.line'
    _description = u'Các dòng định mức'

    normal_work_id = fields.Many2one('dinhmuc.norm.work', string = 'Thuộc định mức')
    hao_phi = fields.Many2one ('dinhmuc.nlm.dict',string = 'Hao phí')
    unit = fields.Char (string = 'Đơn vị', related = 'hao_phi.unit' )
    loai_hao_phi = fields.Selection ([('VL', 'Vật liệu'),
                                     ('NC', 'Nhân công'),
                                     ('M', 'Máy thi công')], string = 'Loại hao phí',  related = 'hao_phi.loai_hao_phi')
    value = fields.Float (string = 'Mức hao phí')

    orgin_unit_price = fields.Float(string='Đơn giá gốc', related = 'hao_phi.unit_price',
                                    help = "Đơn giá theo thông báo giá tại thời điểm thông tư có hiệu lực")

    flex_unit_price = fields.Float(string='Đơn giá thực tế')

    @api.depends('value','orgin_unit_price','flex_unit_price')
    def calc_amount(self):
        for rec in self:
            rec.orgin_amount_price = rec.orgin_unit_price * rec.value
            rec.flex_amount_price = rec.flex_unit_price * rec.value


    orgin_amount_price = fields.Float(string='Thành tiền gốc', compute = 'calc_amount', store = True)
    flex_amount_price = fields.Float(string='Thành tiền thực tế', compute='calc_amount', store=True)




    #####
    #####
    #####

class Normal_work_calc(models.Model):
    '''
            Mô hình đinh mức để tính toán giá trị trực tiếp của một định mức

    '''

    _name = 'dinhmuc.norm.work.calc'
    _description = u'Đơn giá tính toán'

    session_id = fields.Char(string = 'Session ID', index = True)
    dinhmuc_norm_id = fields.Many2one ('dinhmuc.norm.work', string = 'Định mức chuẩn', index = True)

    norm_work_line_calc_ids = fields.One2many ('dinhmuc.norm.work.line.calc','normal_work_calc_id', string = 'Thành phần hao phí')


    @api.depends('norm_work_line_calc_ids')
    def _calc_amount(self):
        for rec in self:
            tt_material = 0
            tt_labor = 0
            tt_machine = 0
            if rec.norm_work_line_calc_ids:
                for line in rec.norm_work_line_calc_ids:

                    if line.hao_phi.loai_hao_phi == 'VL':
                        tt_material += line.flex_amount_price
                    if line.hao_phi.loai_hao_phi == 'NC':
                        tt_labor += line.flex_amount_price
                    if line.hao_phi.loai_hao_phi == 'M':
                        tt_machine += line.flex_amount_price

            rec.total_of_material = tt_material
            rec.total_of_labor = tt_labor
            rec.total_of_machine = tt_machine
            rec.total = tt_material+tt_labor+tt_machine

            if rec.norm_work_line_calc_ids:
                for line in rec.norm_work_line_calc_ids:
                    if line.hao_phi.loai_hao_phi == 'VL':

                        if line.hao_phi.unit == '%':

                            line.flex_unit_price = tt_material/100

                            rec.total_of_material = tt_material + (tt_material/100)*line.value
                            rec.total = rec.total_of_material + tt_labor + tt_machine


    total_of_material = fields.Float(string="Tổng vật liệu", compute='_calc_amount', store=True)
    total_of_labor = fields.Float(string="Tổng nhân công", compute='_calc_amount', store=True)
    total_of_machine = fields.Float(string="Tổng máy", compute='_calc_amount', store=True)
    total = fields.Float(string="Tổng chi phí trực tiếp", compute='_calc_amount', store=True)


class Normal_work_line_calc(models.Model):
    '''
            Mô hình các dòng của đơn giá dựa trên định mức,

    '''

    _name = 'dinhmuc.norm.work.line.calc'
    _description = u'Các dòng tính toán'

    normal_work_calc_id = fields.Many2one('dinhmuc.norm.work.calc', string='Thuộc đơn giá tính toán')
    hao_phi = fields.Many2one('dinhmuc.nlm.dict', string='Hao phí')

    value = fields.Float(string='Mức hao phí')


    flex_unit_price = fields.Float(string='Đơn giá thực tế')
    note = fields.Char (string="Để ghi lại xem cơ sở lấy đơn giá nào (địa phương, thời điểm...")

    @api.depends('value', 'flex_unit_price')
    def calc_amount(self):
        for rec in self:

            rec.flex_amount_price = rec.flex_unit_price * rec.value


    flex_amount_price = fields.Float(string='Thành tiền thực tế', compute='calc_amount', store=True)
