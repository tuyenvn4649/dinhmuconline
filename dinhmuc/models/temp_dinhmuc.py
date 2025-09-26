# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)


class Orgin_Normal_work(models.Model):
    '''
            Mô hình đinh mức gốc,
            Toàn bộ các dòng và các cột định mức gốc lưu ở đây,
    '''

    _name = 'dinhmuc.orgin.norm.work'
    _description = u'Định mức gốc'


    #Còn làm tiếp
    cot_a = fields.Char (string ='Cột A')
    cot_b = fields.Char (string = 'Cột B', index = True)
    cot_c = fields.Char (string = 'Cột C')
    cot_d = fields.Char (string ='Cột D')
    cot_e = fields.Char(string='Cột E')
    cot_f = fields.Char(string='Cột F')
    cot_g = fields.Char(string='Cột G')

    has_import = fields.Boolean(string = 'Đã nhập')
