# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)

class Unit_Price_nc(models.Model):
    '''
            Mô hình đơn giá ca máy theo địa phương, vùng, khu vực, thời gian

    '''

    _name = 'dinhmuc.unit.price.machine'
    _description = u'Đơn giá ca máy theo địa phương, khu vực, vùng, năm'


    name = fields.Char("Tên máy")
    code_machine = fields.Char("Mã máy")
    code_dp = fields.Char ('Mã tỉnh thành phố', index = True)
    year_apply = fields.Char("Năm áp dụng", index=True)
    announce_number = fields.Char("Số hiệu văn bản")
    date_announce = fields.Date("Ngày công bố")
    unit_price_1 = fields.Integer("Đơn giá 1")
    unit_price_2 = fields.Integer("Đơn giá 2")
    unit_price_3 = fields.Integer("Đơn giá 3")
    unit_price_4 = fields.Integer("Đơn giá 4")
    unit_price_5 = fields.Integer("Đơn giá 5")

    note = fields.Char("Ghi chú")
    has_import = fields.Boolean(string="Đã nhập vào DB", default=False)

    def create_price_list_for_this_machine(self):
        self.ensure_one()
        if self.has_import == True:
            return
        province = self.env['dinhmuc.province'].sudo().search([('code', '=', self.code_dp)], limit=1)
        tech_str = []
        for zone_unit_price in province.zone_unit_price_ids:
            tech_str.append(zone_unit_price.tech_zone)

        # Step 2: Get all máy (trong model: 'dinhmuc.nlm.dict')
        nlm_dict_model = self.env['dinhmuc.nlm.dict'].sudo()
        domain_01 = [('loai_hao_phi', '=', 'M'),('code','=',self.code_machine)]
        nlm_dict_objs = nlm_dict_model.search(domain_01)
        for nlm_dict_obj in nlm_dict_objs:
            i=0
            for teach_s in tech_str:
                zone_string = teach_s.split('-')
                i+=1
                if i == 1:
                    unit_price = self.unit_price_1
                elif i == 2:
                    unit_price = self.unit_price_2
                elif i == 3:
                    unit_price = self.unit_price_3
                elif i == 4:
                    unit_price = self.unit_price_4
                elif i == 5:
                    unit_price = self.unit_price_5
                vals = {
                    'name': nlm_dict_obj.id,
                    'unit_price': unit_price,
                    'period': self.year_apply,
                    'state_id': province.id,
                    'zone': zone_string[0],
                    'sub_zone': zone_string[1],
                }
                nlm_price_line_obj = self.env['dinhmuc.nlm.price.line'].sudo().create(vals)
                if nlm_price_line_obj:
                    nlm_dict_obj.sudo().write({'price_line_ids': [(4, nlm_price_line_obj.id)]})
                nlm_dict_obj.sudo().arrange_zone_id_for_price_line()
            # _logger.info("TMI DINH MUC TEST RUN 2 nlm_price_line_obj ----- :%s " % nlm_price_line_obj)
        self.sudo().write({'has_import': True})

    def create_price_list_for_all_machine_in_this_provice(self):
        self.ensure_one()
        all_machine_in_this_provice = self.search ([('code_dp','=',self.code_dp),('has_import','=',False)])
        for machine in all_machine_in_this_provice:
            machine.create_price_list_for_this_machine()