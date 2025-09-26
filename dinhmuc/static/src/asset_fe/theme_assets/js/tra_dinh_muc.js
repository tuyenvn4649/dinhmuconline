(function ($) {
    /* Trang chi tiet DM */
    $(document).ready(function () {
        $("#select-search-province,#select-search-zonesalary").select2({
        placeholder: "",
        dropdownCssClass: "category-member",
        allowClear: true,
        });

        $("#select-search-zone").select2({
        placeholder: "Vùng 1",
        dropdownCssClass: "category-member",
        allowClear: true,
        });
        $("#switch-s1").on('change', function(){
            if ($('#switch-s1').prop('checked')) {
                console.log('Checkbox được chọn');
            } else {
                console.log('Checkbox chưa được chọn');
            }

        });


        $("#select-search-province").on('change', function() {
            var location_code = this.value;
            var csrf_token = $("#csrf_token").val();

            const request1 = $.ajax({
                                url: "/dinhmuc/api-get-zone-in-local",
                                type: 'POST',
                                data: { local_id:location_code,
                                        csrf_token : csrf_token
                                     },
                            });

            Promise.all([request1,])
            .then(function (responses) {
                const response1 = responses[0]; // Kết quả của yêu cầu 1
                $("#select-zone-unit-price").html(response1);
                $("#select-zone-unit-price").select2({
                    placeholder: "",
                    dropdownCssClass: "category-member",
                    allowClear: true,
                    });

                $("#submit-select-local").removeAttr ("disabled");


            })
            .catch(function (error) {
                console.error("Error with one or more requests:", error);
            });


        });

        $("#select-zone-unit-price").on('change', function() {
             $("#submit-select-local").removeAttr ("disabled");
         });


        $("#submit-select-local").on('click', function(e) {
            e.preventDefault();
            $(this).html('<span class = "text-muted">Đang tra  </span><div class="dm-spin-dots spin-sm">\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '            </div>');

            var location_id =$("#select-search-province").val();
            var sub_location_id =$("#select-zone-unit-price").val();
            var work_dict_id = $("#work-dict-id").attr("data-norm-id");
            var project_volume = $("#select-quy-mo-du-an").val();
            var project_kind = $("#select-loai-hinh-cong-trinh").val();
            var project_as_line = 0;
            if ($('#switch-s1').prop('checked')) {
                project_as_line = 1;
                }
            var cpc_as_labor = 0;
            if ($('#switch-s2').prop('checked')) {
                cpc_as_labor = 1;
                }


            var csrf_token = $("#csrf_token").val();
            const request1 = $.ajax({
                                url: "/dinhmuc/api-dinhmuc-2",
                                type: 'POST',
                                data: {
                                        work_dict_id: work_dict_id,
                                        zone_id: sub_location_id,
                                        project_volume:project_volume,
                                        project_kind:project_kind,
                                        project_as_line:project_as_line,
                                        cpc_as_labor:cpc_as_labor,
                                        csrf_token : csrf_token
                                     },
                            });
            const request2 = $.ajax({
                                url: "/dinhmuc/api-subzone",
                                type: 'POST',
                                data: { zone_id:sub_location_id,
                                        csrf_token : csrf_token
                                     },
                            });
            Promise.all([request1,request2])
            .then(function (responses) {
                const response1 = responses[0]; // Kết quả của yêu cầu 1
                const response2 = responses[1]; // Kết quả của yêu cầu 2
                $("#table-norm-work-detail").html(response1);
                $("#apply-to-sub-zone").html(response2);

                $("#submit-select-local").html("<i class=\"uil uil-search\"></i> Tra cứu");
                $("#submit-select-local").attr("disabled", "disabled");
                var tooltips = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
                        tooltips.forEach(function (tooltip) {
                            new bootstrap.Tooltip(tooltip);
                        });

            })
            .catch(function (error) {
                console.error("Error with one or more requests:", error);
            });
            //alert("Hi "+ location_id + ", " + sub_location_id);
        });


        $("#select-quy-mo-du-an").on('change', function(e) {
            e.preventDefault();
            var sub_location_id =$("#select-zone-unit-price").val();
            var work_dict_id = $("#work-dict-id").attr("data-norm-id");
            var project_volume = $("#select-quy-mo-du-an").val();
            console.log( project_volume);
            var project_kind = $("#select-loai-hinh-cong-trinh").val();
            var project_as_line = 0;
            if ($('#switch-s1').prop('checked')) {
                project_as_line = 1;
                }
            var cpc_as_labor = 0;
            if ($('#switch-s2').prop('checked')) {
                cpc_as_labor = 1;
                }
            var csrf_token = $("#csrf_token").val();
            const request1 = $.ajax({
                                url: "/dinhmuc/api-dinhmuc-2",
                                type: 'POST',
                                data: {
                                        work_dict_id: work_dict_id,
                                        zone_id: sub_location_id,
                                        project_volume:project_volume,
                                        project_kind:project_kind,
                                        project_as_line:project_as_line,
                                        cpc_as_labor:cpc_as_labor,
                                        csrf_token : csrf_token
                                     },
                            });
            const request2 = $.ajax({
                                url: "/dinhmuc/api-subzone",
                                type: 'POST',
                                data: { zone_id:sub_location_id,
                                        csrf_token : csrf_token
                                     },
                            });
            Promise.all([request1,request2])
            .then(function (responses) {
                const response1 = responses[0]; // Kết quả của yêu cầu 1
                const response2 = responses[1]; // Kết quả của yêu cầu 2
                $("#table-norm-work-detail").html(response1);
                $("#apply-to-sub-zone").html(response2);


                var tooltips = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
                        tooltips.forEach(function (tooltip) {
                            new bootstrap.Tooltip(tooltip);
                        });
            })
            .catch(function (error) {
                console.error("Error with one or more requests:", error);
            });
            //alert("Hi "+ location_id + ", " + sub_location_id);
        });

        $("#select-loai-hinh-cong-trinh").on('change', function(e) {
            e.preventDefault();
            var sub_location_id =$("#select-zone-unit-price").val();
            var work_dict_id = $("#work-dict-id").attr("data-norm-id");
            var project_volume = $("#select-quy-mo-du-an").val();
            console.log( project_volume);
            var project_kind = $("#select-loai-hinh-cong-trinh").val();
            var project_as_line = 0;
            if ($('#switch-s1').prop('checked')) {
                project_as_line = 1;
                }
            var cpc_as_labor = 0;
            if ($('#switch-s2').prop('checked')) {
                cpc_as_labor = 1;
                }
            var csrf_token = $("#csrf_token").val();
            const request1 = $.ajax({
                                url: "/dinhmuc/api-dinhmuc-2",
                                type: 'POST',
                                data: {
                                        work_dict_id: work_dict_id,
                                        zone_id: sub_location_id,
                                        project_volume:project_volume,
                                        project_kind:project_kind,
                                        project_as_line:project_as_line,
                                        cpc_as_labor:cpc_as_labor,
                                        csrf_token : csrf_token
                                     },
                            });
            const request2 = $.ajax({
                                url: "/dinhmuc/api-subzone",
                                type: 'POST',
                                data: { zone_id:sub_location_id,
                                        csrf_token : csrf_token
                                     },
                            });
            Promise.all([request1,request2])
            .then(function (responses) {
                const response1 = responses[0]; // Kết quả của yêu cầu 1
                const response2 = responses[1]; // Kết quả của yêu cầu 2
                $("#table-norm-work-detail").html(response1);
                $("#apply-to-sub-zone").html(response2);


                var tooltips = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
                        tooltips.forEach(function (tooltip) {
                            new bootstrap.Tooltip(tooltip);
                        });

            })
            .catch(function (error) {
                console.error("Error with one or more requests:", error);
            });
        });






        $("#switch-s1,#switch-s2").on('change', function(e) {
            e.preventDefault();
            var sub_location_id =$("#select-zone-unit-price").val();
            var work_dict_id = $("#work-dict-id").attr("data-norm-id");
            var project_volume = $("#select-quy-mo-du-an").val();
            console.log( project_volume);
            var project_kind = $("#select-loai-hinh-cong-trinh").val();
            var project_as_line = 0;
            if ($('#switch-s1').prop('checked')) {
                project_as_line = 1;
                }
            var cpc_as_labor = 0;
            if ($('#switch-s2').prop('checked')) {
                cpc_as_labor = 1;
                }
            var csrf_token = $("#csrf_token").val();
            const request1 = $.ajax({
                                url: "/dinhmuc/api-dinhmuc-2",
                                type: 'POST',
                                data: {
                                        work_dict_id: work_dict_id,
                                        zone_id: sub_location_id,
                                        project_volume:project_volume,
                                        project_kind:project_kind,
                                        project_as_line:project_as_line,
                                        cpc_as_labor:cpc_as_labor,
                                        csrf_token : csrf_token
                                     },
                            });
            const request2 = $.ajax({
                                url: "/dinhmuc/api-subzone",
                                type: 'POST',
                                data: { zone_id:sub_location_id,
                                        csrf_token : csrf_token
                                     },
                            });
            Promise.all([request1,request2])
            .then(function (responses) {
                const response1 = responses[0]; // Kết quả của yêu cầu 1
                const response2 = responses[1]; // Kết quả của yêu cầu 2
                $("#table-norm-work-detail").html(response1);
                $("#apply-to-sub-zone").html(response2);
                var tooltips = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
                        tooltips.forEach(function (tooltip) {
                            new bootstrap.Tooltip(tooltip);
                        });

            })
            .catch(function (error) {
                console.error("Error with one or more requests:", error);
            });

        });







        //Tạm thời dừng js này bằng cách đổi tên

        $("#select-search-province-2").on('change', function() {
            var location_code = this.value;
            var zone = $("#select-search-zone").val();
            var year = $("#select-search-zonesalary").val();
            var work_dict_id = $("#work-dict-id").attr("data-norm-id");

            var csrf_token = $("#csrf_token").val();

            console.log("Hi console log---------work_dict_id----------  "+work_dict_id);

            const request1 = $.ajax({
                                url: "/get_zonesalary_min",
                                type: 'POST',
                                data: { year:year,

                                        zone: zone,
                                        csrf_token : csrf_token
                                     },
                                /*
                                success: function(result){
                                    $("#salary-min-output").html(result);
                                    },
                                error: function() {
                                    return false;
                                    }
                                */
                            });

            const request2 = $.ajax({

                                url: "/dinhmuc/api-dinhmuc",
                                type: 'POST',
                                data: { period_id:year,
                                        zone_id: zone,
                                        state_code: location_code,
                                        work_dict_id: work_dict_id,

                                        csrf_token : csrf_token
                                     },

                            });

            Promise.all([request1, request2])
            .then(function (responses) {
                const response1 = responses[0]; // Kết quả của yêu cầu 1
                const response2 = responses[1]; // Kết quả của yêu cầu 2

                //console.log("Response from URL 1:", response1);
                //console.log("Response from URL 2:", response2);
                $("#salary-min-output").html(response1);
                $("#table-norm-work-detail").html(response2);

            })
            .catch(function (error) {
                console.error("Error with one or more requests:", error);
            });






            //work_dict_id, state_id=None, period_id=None, zone_id=1,








            });

        //\Tạm thời dừng js này bằng cách đổi tên


        $("#select-search-zonesalary").on('change', function() {
            var year = this.value;
            var zone = $("#select-search-zone").val();
            //var zone  = $('#select-search-zone').select2('data').value;

            var csrf_token = $("#csrf_token").val();
            console.log("Hi console log---------select-search-zone----------  "+zone);
            console.log("Hi console log---------select-search-zonesalary----------  "+year);
            $.ajax({
                    url: "/get_zonesalary_min",
                    type: 'POST',

                    data: { year:year,
                            zone: zone,
                            csrf_token : csrf_token
                         },
                    success: function(result){

                        $("#salary-min-output").html(result)
                        },
                    error: function() {

                        return false
                        }
                    });

            });
        $("#select-search-zone").on('change', function() {
            var zone = $("#select-search-zone").val();
            var year = $("#select-search-zonesalary").val();
            var csrf_token = $("#csrf_token").val();

            $.ajax({
                    url: "/get_zonesalary_min",
                    type: 'POST',
                    data: { year:year,
                            zone: zone,
                            csrf_token : csrf_token
                         },
                    success: function(result){
                        $("#salary-min-output").html(result)
                        },
                    error: function() {
                        return false
                        }
                    });

            });


    });

})(jQuery);