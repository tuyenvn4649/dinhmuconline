(function ($) {
    /* Open search DM */
    $(document).ready(function () {
    $("#a14").keyup(function(){
            var string_input = $("#a14").val();
            if (string_input.length > 3) {
                $("#normal_found_result").html('<div class="dm-spin-dots spin-sm">\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '                <span class="spin-dot badge-dot dot-primary"></span>\n' +
                    '            </div>');


                var work_dict_categ = $("#select-search-in-work-dict-categ").val();
                var csrf_token = $("#csrf_token").val();
                //console.log("Hi console log---------work_dict_categ----------  "+work_dict_categ);
                $.ajax({
                    url: "/tra-ma-dinh-muc",
                    type: 'POST',

                    data: { keywork:string_input,
                            work_dict_categ: work_dict_categ,
                            csrf_token : csrf_token
                         },
                    success: function(result){
                        //$("#wrap_normal_found_result").show();
                        $("#normal_found_result").html(result);

                        // Tái khởi tạo Bootstrap tooltip trên nội dung mới
                        var tooltips = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
                        tooltips.forEach(function (tooltip) {
                            new bootstrap.Tooltip(tooltip);
                        });


                        },
                    error: function() {

                        return false;
                        }
                    });




            }
            else {
                return false
            }


        });
    });

})(jQuery);