# -*- coding: utf-8 -*-
###################################################################################
#
#    Copyright (c) 2024 tmistones.com
#
#
#
###################################################################################

{
    "name": "TMI Dinh muc online new version",
    "summary": """To create a new dinhmuconline.com website""",
    "version": "16.0.1.0.0",
    "category": "Application",
    "website": "https://dinhmuconline.com",
    'live_test_url': 'https://test.dinhmuconline.com',
    "author": "tmistones.com",
    "contributors": [
        u"Vũ Ngọc Tuyến <https://tuyenvn4649.github.io/>",
    ],
    "depends": ['website'
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/data.xml",
        "data/dinhmuc.province.csv",
        'views/menu.xml',
        'views/work_dict.xml',
        'views/nlm_dict.xml',
        'views/vl_nc_m_dict_view.xml',
        'views/dinhmuc.xml',
        'views/zonesalary_min.xml',
        'views/price_list.xml',
        'views/vietnam_province.xml',
        'views/thong_bao_gia_nc.xml',
        'views/unit_price_nc.xml',
        'views/unit_price_machine.xml',
        'views/data_to_classification.xml',
        'views/branch.xml',
        'views/cms.xml',
        'views/side_bar.xml',
        'views/base_templates.xml',
        'views/home_page.xml',
        'views/detail_dinhmuc.xml',
        'views/tra_dinh_muc_templates.xml',
        'views/pages_templates.xml',
        'views/cms_template.xml',
        'views/norm_files_templates.xml',
        'views/temp_dinhmuc.xml',

    ],




    'assets':{
        'dinhmuc.assets_frontend':[
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery/jquery-3.5.1.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery/jquery-ui.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/bootstrap/popper.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/bootstrap/bootstrap.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/moment/moment.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/accordion.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/apexcharts.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/autoComplete.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/Chart.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/daterangepicker.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/drawer.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/dynamicBadge.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/dynamicCheckbox.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/footable.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/fullcalendar@5.2.0.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/google-chart.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery-jvectormap-2.0.5.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery-jvectormap-world-mill-en.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery.countdown.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery.filterizr.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery.magnific-popup.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery.peity.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/jquery.star-rating-svg.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/leaflet.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/leaflet.markercluster.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/loader.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/message.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/moment.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/muuri.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/notification.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/popover.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/select2.full.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/slick.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/trumbowyg.min.js',
            '/dinhmuc/static/src/asset_fe/vendor_assets/js/wickedpicker.min.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/apexmain.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/charts.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/drag-drop.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/footable.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/full-calendar.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/googlemap-init.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/icon-loader.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/jvectormap-init.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/leaflet-init.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/main.js',
        ],
        'dinhmuc.normal_tmi':[
            '/dinhmuc/static/src/asset_fe/theme_assets/js/normal_tmi.js',
            '/dinhmuc/static/src/asset_fe/theme_assets/js/tra_dinh_muc.js'
        ],
    },
    'demo': [

    ],
    "images": [],
    "external_dependencies": {},
    "application": True,
    "installable": True,
    "license": 'OPL-1',
    'assets': {


        },

}

