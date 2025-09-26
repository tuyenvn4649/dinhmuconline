# -*- coding: utf-8 -*-
###################################################################################
#
#    Copyright (c) 2025 dinhmuconline.com
#
#
#
#
#
###################################################################################


from odoo import _, api, models, fields

import logging
logging.basicConfig(level=logging.INFO)
_logger = logging.getLogger(__name__)

class Dinhmuc_criteria_type(models.Model):

    '''
    Các chỉ tiêu để lấy dữ liệu (VD loại bảng 3.1 trong thông tư 11
    '''

    _name = "dinhmuc.criteria.type"
    _description = u'Tên loại chỉ tiêu'

    name = fields.Char(string = "Chỉ tiêu lấy giá trị")
    code = fields.Char(string = 'Mã chỉ tiêu')

    #project_type = fields.Char ("Loại công ")

class Dinhmuc_project_volume(models.Model):
    _name = "dinhmuc.project.volume"
    _description = u'Quy mô dự án'
    name = fields.Char(string="Mô tả")
    max_project_volume = fields.Integer(string="Giá trị tối đa (tỷ)")

class Dinhmuc_project_type_quy_mo(models.Model):
    _name = "dinhmuc.project.type.quymo"
    _description = u'Loại dự án'
    name = fields.Char(string="Mô tả")
    show_on_website = fields.Boolean(string = "Hiển thị trên web", default = True)


class Dinhmuc_criteria_classification(models.Model):

    _name = "dinhmuc.criteria.classification"
    _description = u'Giá trị các hệ số'
    name = fields.Char( string ="Loại công trình ")
    target = fields.Many2one('dinhmuc.criteria.type',string = 'Loại chỉ tiêu')
    project_volume = fields.Many2one('dinhmuc.project.volume', string = "Quy mô dự án")
    project_type = fields.Many2one('dinhmuc.project.type.quymo', string="Loại dự án")
    value = fields.Float (string = "Giá trị (%)")



