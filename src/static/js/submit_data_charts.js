fetch('/static/json/countries-50m.json')
    .then((r) => r.json())
    .then((data) => {
        const countries = ChartGeo.topojson.feature(data, data.objects.countries).features;

        fetch('/api/countries/available')
            .then(response => response.json())
            .then(avail_data => {

                function is_available(d ) {
                    if (available_country_names.has(d.properties.name)) {
                        return 1
                    } return 0
                }
                
                function create_bg_colors(countries) {
                    var background_color = []
                    for (let elem of countries) {
                        if (is_available(elem)) {
                            background_color.push('rgba(98, 175, 15, 0.9)')
                        }
                        else {
                            background_color.push('rgba(95, 95, 95, 0.9)')
                        }
                    }
                    return background_color
                }

                const available_country_names = new Set(avail_data.data)

                var data = countries.map((d) => ({
                    feature: d,
                    value: is_available(d, available_country_names)
                }))

                const country_chart = new Chart(document.getElementById('worldcardCS').getContext('2d'), {
                    type: 'choropleth',
                    data: {
                        labels: countries.map((d) => d.properties.name),
                        datasets: [
                            {
                                label: 'Countries',
                                data: data,
                                backgroundColor: create_bg_colors(countries)
                            },
                        ],
                    },
                    options: {
                        showOutline: true,
                        showGraticule: true,
                        plugins: {
                            legend: {
                                display: false,
                            },
                            tooltip: {
                                callbacks: {
                                    label: function (tooltipItem) {
                                        country_name = tooltipItem.raw.feature.properties.name
                                        if (available_country_names.has(country_name)) {
                                            return `${country_name}: data provided`
                                        }
                                        return `${country_name}: no data available`
                                    }
                                },
                            },
                        },
                        scales: {
                            xy: {
                                projection: 'equalEarth',
                            },
                            color: {
                                legend: {
                                    width: 0,
                                    length: 0,
                                }
                            },
                        },
                        onClick: (evt, elems) => {
                            var country_name = elems[0].element.feature.properties.name
                            if (available_country_names.has(country_name)){
                                console.log(country_name, "is available")
                                var getUrl = window.location;
                                var baseUrl = getUrl.protocol + "//" + getUrl.host + "/visualAnon/"
                                var url = baseUrl + encodeURIComponent(country_name)
                                window.open(url)
                            }else{
                                console.log(country_name, "not available")
                            }

                          }
                        
                    },
                });
            });
    });