# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)




class HE_SO_CAP_BAC(models.Model):

    '''
            Mô hình mô tả hệ số cấp bậc, hệ số này quy định bởi Nghị định (Cấp chính phủ ban hành)
    '''

    _name = 'dinhmuc.heso_capbac'
    _description = u'Hệ số cấp bậc nhân công'

    name = fields.Char('Cấp bậc')

    rate = fields.Float(string='Hệ số cấp bậc')


class MUC_LUONG_TOI_THIEU_VUNG(models.Model):
    '''


    '''

    _name = 'dinhmuc.zonesalary_min'
    _description = u'Hệ số cấp bậc nhân công'

    name = fields.Char('Tên')
    year = fields.Char('Năm')
    thoi_diem_ap_dung = fields.Char(string='Thời gian áp dụng')
    co_so_phap_ly = fields.Char(string='Cơ sở pháp lý')
    zone1_value = fields.Integer(string='Mức lương tối thiểu vùng 1')
    zone2_value = fields.Integer(string='Mức lương tối thiểu vùng 2')
    zone3_value = fields.Integer(string='Mức lương tối thiểu vùng 3')
    zone4_value = fields.Integer(string='Mức lương tối thiểu vùng 4')

class THONG_BAO_GIA_NC(models.Model):
    '''
            Mô hình thông báo đơn giá nhân công cấp tỉnh,
            Thông tư 13/2021/TT-BXD

    '''

    _name = 'dinhmuc.thongbaogia_nc'
    _description = u'Thông báo giá nhân công cấp tỉnh'
    name = fields.Char('Tên thông báo')
    province = fields.Many2one ('dinhmuc.province', string = 'Tỉnh thành phố ban hành')

    quyet_dinh_so = fields.Char(string = 'Quyết định số')

    ngay_ban_hanh = fields.Date (string = 'Ngày ban hành')

    chi_tiet_gia_ids = fields.One2many ('dinhmuc.thongbaogia_nc.line', 'thongbaogia_nc_id', string = 'Chi tiết')


class THONG_BAO_GIA_NC_LINE(models.Model):
    '''
            Mô hình dòng chi tiết thông báo đơn giá nhân công cấp tỉnh,

    '''

    _name = 'dinhmuc.thongbaogia_nc.line'
    _description = u'Dòng chi tiết thông báo giá nhân công cấp tỉnh'

    name = fields.Char ('Mô tả')
    thongbaogia_nc_id = fields.Many2one ('dinhmuc.thongbaogia_nc', string ="Thuộc thông báo số")

    value = fields.Integer(string="Giá trị")
    group = fields.Selection([('1', 'Nhóm 1'),
                              ('2', 'Nhóm 2'),
                              ('3', 'Nhóm 3'),
                              ('4', 'Nhóm 4'),
                              ('KS', 'Kỹ sư'),
                              ('NN', 'Nghệ nhân'),
                              ('TT', 'Tàu thuyền'),
                              ('TL', 'Thợ lặn')], string = "Nhóm, loại")
    zone = fields.Integer (string ='Vùng')
    area = fields.Integer(string='Khu vực')
    he_so_cap_bac = fields.Float (string = 'Hệ số cấp bậc')
