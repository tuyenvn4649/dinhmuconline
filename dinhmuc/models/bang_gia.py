# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)

class Material_Price_List(models.Model):

    '''
            Mô hình giá vật liệu
            Mong muốn tạo ra bảng dữ liệu để có thể cập nhật giá VL tại mọi thời điểm
            Sau đó có thể tra cứu để đưa vào bảng tính giá trị định mức công việc.

            Các trường dữ liệu quan trọng bao gồm
            Tên -> liên kết tới Từ điển VL NC M
            Mã tỉnh thành

            Giá

            Kỳ, khoảng thời gian áp dụng.

                Đối với vật liệu ????


    '''

    _name = 'dinhmuc.material.price.list'
    _description = u'Bảng giá vật liệu (theo dòng)'

    name = fields.Many2one ('dinhmuc.nlm.dict',
                            string = 'Liên kết đến VL NC M',
                            domain = "[('loai_hao_phi','=','VL')]")
    province_code = fields.Char (string ='Mã hiệu địa phương')
    province = fields.Many2one ('dinhmuc.province', string = 'Địa phương')
    period_apply = fields.Char (string = 'Thời gian áp dụng')
    thong_bao_kem_theo = fields.Char (string = 'Thông báo kèm theo')


class Labour_Price_List(models.Model):
    '''
            Mô hình giá nhân công


    '''

    _name = 'dinhmuc.labour.price.list'
    _description = u'Bảng giá nhân công (theo dòng)'

    name = fields.Many2one('dinhmuc.nlm.dict',
                           string='Liên kết đến VL NC M',
                           domain="[('loai_hao_phi','=','NC')]")
    province_code = fields.Char(string='Mã hiệu địa phương')
    province = fields.Many2one('dinhmuc.province', string='Địa phương')
    period_apply = fields.Char(string='Thời gian áp dụng') # Có thể M2O tới bảng dinhmuc.zonesalary_min
    period_apply_m2o = fields.Many2one('dinhmuc.zonesalary_min', string='Thời gian áp dụng')  # Có thể M2O tới bảng dinhmuc.zonesalary_min
    thong_bao_kem_theo = fields.Char(string='Thông báo kèm theo')
