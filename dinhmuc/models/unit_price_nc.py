# -*- coding: utf-8 -*-


from odoo import api, fields, models, tools


import logging
_logger = logging.getLogger(__name__)


class Unit_Price_nc(models.Model):
    '''
            Mô hình đơn giá nhân công theo địa phương, vùng, khu vực, thời gian

    '''

    _name = 'dinhmuc.unit.price.labor'
    _description = u'Đơn giá nhân công theo địa phương, khu vực, vùng, năm'

    @api.depends ('code_dp','labor_group')
    def calc_name(self):
        for rec in self:
            if rec.code_dp and rec.labor_group:
                rec.name = rec.code_dp + ' - '+rec.labor_group


    name = fields.Char("Tên nhân công", compute = 'calc_name', store = True )


    code_dp = fields.Char ('Mã tỉnh thành phố', index = True)
    name_dp = fields.Char('Tên tỉnh thành phố')
    year_apply = fields.Char ("Năm áp dụng", index = True)
    labor_group = fields.Char ("Nhóm nhân công", index = True)
    @api.depends ('labor_group')
    def calc_labor_group(self):
        for rec in self:
            if rec.labor_group:
                #work.name[:59] + '...'+work.name[-20:]
                if rec.labor_group [:4] == 'Nhân':
                    rec.labor_group_2 = rec.labor_group [-6:].lower()

    labor_group_2 = fields.Char("Nhóm nhân công 2", compute = 'calc_labor_group' ,store = True)
    zone = fields.Integer ("Vùng")
    area = fields.Integer("Khu vực")
    unit_price = fields.Integer ("Mức lương bình quân 3,5/7")
    date_announce = fields.Date ("Ngày công bố")
    note = fields.Char("Ghi chú")
    announce_number = fields.Char("Số hiệu văn bản")

    has_import = fields.Boolean (string ="Đã nhập vào DB", default = False)

    def create_price_list_for_this_labor(self):
        self.ensure_one()
        if self.has_import == True:
            return
        #Step 1: Lấy id của địa phương

        province = self.env['dinhmuc.province'].sudo().search ([('code', '=', self.code_dp)], limit = 1)
        #_logger.info("TMI DINH MUC TEST RUN 0 nlm_dict_objs ----- :%s " % province.name)

        #Step 2: Get all nhân công (trong model: 'dinhmuc.nlm.dict') thuộc nhóm này.

        nlm_dict_model = self.env['dinhmuc.nlm.dict'].sudo()
        domain_01 = [('loai_hao_phi', '=', 'NC')]
        nlm_dict_objs = nlm_dict_model.search (domain_01)
        if self.labor_group_2:
            for nlm_dict_obj in nlm_dict_objs:
                labor_group_1 = nlm_dict_obj.name[-6:].lower()
                if labor_group_1 == self.labor_group_2:
                    #_logger.info("TMI DINH MUC TEST RUN 1 nlm_dict_objs ----- :%s " % nlm_dict_obj.name)

                    vals = {
                        'name': nlm_dict_obj.id,
                        'unit_price': nlm_dict_obj.he_so_cap_bac * (self.unit_price / 1.52),
                        'period': self.year_apply,
                        'state_id': province.id,
                        'zone': self.zone,
                        'sub_zone': self.area,
                    }
                    #_logger.info("TMI DINH MUC TEST RUN 2 vals ----- :%s " % vals)
                    nlm_price_line_obj = self.env['dinhmuc.nlm.price.line'].sudo().create(vals)
                    if nlm_price_line_obj:
                         nlm_dict_obj.sudo().write ({'price_line_ids':[(4,nlm_price_line_obj.id)]})
                    #_logger.info("TMI DINH MUC TEST RUN 2 nlm_price_line_obj ----- :%s " % nlm_price_line_obj)
                self.sudo().write({'has_import': True})


        else:
            if self.labor_group == 'Kỹ sư':
                for nlm_dict_obj in nlm_dict_objs:
                    labor_group_1 = nlm_dict_obj.name[:5]
                    #_logger.info("TMI DINH MUC TEST RUN 0 Kỹ sư :%s" %labor_group_1)
                    if labor_group_1 == self.labor_group:
                        vals = {
                            'name': nlm_dict_obj.id,
                            'unit_price': nlm_dict_obj.he_so_cap_bac * (self.unit_price / 1.4),
                            'period': self.year_apply,
                            'state_id': province.id,
                            'zone': self.zone,
                            'sub_zone': self.area,
                        }
                        nlm_price_line_obj = self.env['dinhmuc.nlm.price.line'].sudo().create(vals)
                        if nlm_price_line_obj:
                            nlm_dict_obj.sudo().write({'price_line_ids': [(4, nlm_price_line_obj.id)]})
                    self.sudo().write({'has_import': True})
                #Áp giá nhân công kỹ sư ở đây
                #_logger.info("TMI DINH MUC TEST RUN 0 Kỹ sư ---  :")
            if self.labor_group == 'Thợ lặn':
                for nlm_dict_obj in nlm_dict_objs:
                    labor_group_1 = nlm_dict_obj.name[:7]
                    _logger.info("TMI DINH MUC TEST RUN 0 Thợ lặn :%s" %labor_group_1)
                    if labor_group_1 == self.labor_group:
                        vals = {
                            'name': nlm_dict_obj.id,
                            'unit_price': nlm_dict_obj.he_so_cap_bac * (self.unit_price / 1.1),
                            'period': self.year_apply,
                            'state_id': province.id,
                            'zone': self.zone,
                            'sub_zone': self.area,
                        }
                        nlm_price_line_obj = self.env['dinhmuc.nlm.price.line'].sudo().create(vals)
                        if nlm_price_line_obj:
                            nlm_dict_obj.sudo().write({'price_line_ids': [(4, nlm_price_line_obj.id)]})
                    self.sudo().write({'has_import': True})
                # Áp giá nhân công thợ lặn ở đây
                _logger.info("TMI DINH MUC TEST RUN 0 thợ lặn:")
            #Các loại nhân công khác sẽ tiếp tục add ở đây

