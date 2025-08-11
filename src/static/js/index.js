$('#country').change(function(){
   let selected_country = $('#country').val()
   LoadForm(selected_country)
   ClearCharts()
   AnonEval()
   LoadChart('/charts/height', heightDistributionCanvas, heightDistributionChart, '#heightDistributionCard')
   LoadChart('/charts/weight', weightDistributionCanvas, weightDistributionChart, '#weightDistributionCard')
});
$('#district').change(function(){
   AnonEval()
   LoadChart('/charts/district', districtDistributionCanvas, districtDistributionChart, '#districtDistributionCard')
   LoadChart('/charts/height', heightDistributionCanvas, heightDistributionChart, '#heightDistributionCard')
   LoadChart('/charts/weight', weightDistributionCanvas, weightDistributionChart, '#weightDistributionCard')
});
$('#sex').change(function(){
    AnonEval()
    LoadChart('/charts/district', districtDistributionCanvas, districtDistributionChart, '#districtDistributionCard')
    LoadChart('/charts/height', heightDistributionCanvas, heightDistributionChart, '#heightDistributionCard')
    LoadChart('/charts/weight', weightDistributionCanvas, weightDistributionChart, '#weightDistributionCard')
});
$('#age').change(function(){
    AnonEval()
    LoadChart('/charts/district', districtDistributionCanvas, districtDistributionChart, '#districtDistributionCard')
    LoadChart('/charts/height', heightDistributionCanvas, heightDistributionChart, '#heightDistributionCard')
    LoadChart('/charts/weight', weightDistributionCanvas, weightDistributionChart, '#weightDistributionCard')
});
$('#height').change(function(){
    AnonEval()
    LoadChart('/charts/height', heightDistributionCanvas, heightDistributionChart, '#heightDistributionCard')
});
$('#weight').change(function(){
    AnonEval()
    LoadChart('/charts/weight', weightDistributionCanvas, weightDistributionChart, '#weightDistributionCard')
});

function ClearCharts(){
    $('#districtDistributionCard').attr("hidden", true);
    $('#heightDistributionCard').attr("hidden", true);
    $('#weightDistributionCard').attr("hidden", true);
    $('#fullDistributionCard').attr("hidden", true);
}

function LoadForm(selected_country){
    selected_country = `${encodeURIComponent(selected_country)}`

    url = `/forms/district/${selected_country}`
    $('#district').load(url, function () {
        $('#district').selectpicker('refresh');
    });

    url = `/forms/age/${selected_country}`
    $('#age').load(url, function () {
        $('#age').selectpicker('refresh');
    });

    url = `/forms/height/${selected_country}`
    $('#height').load(url, function () {
        $('#height').selectpicker('refresh');
    });

    url = `/forms/weight/${selected_country}`
    $('#weight').load(url, function () {
        $('#weight').selectpicker('refresh');
    });

    $('#sex').val('')
    $('#sex').selectpicker('refresh');
}

function EvaluateForm() {
    var data = {
        "country": $("#country").val(),
        "districts": $("#district").val(),
        "sex": $("#sex").val(),
        "ages": $("#age").val(),
        "heights": $("#height").val(),
        "weights": $("#weight").val()
    }
    return data
}

function AnonEval(){
    url = '/eval/check'
    $.ajax({
        url: url,
        type: 'post',
        dataType: 'html',
        contentType: 'application/json',
        data: JSON.stringify(EvaluateForm()),
        success: function (data) {
            $("#anonEvalResult").html(data)
        },
        error: function (data){
            $("#anonEvalResult").html('')
        }
    });
    LoadChart('/charts/full', fullDistributionCanvas, fullDistributionChart, '#fullDistributionCard')
};
