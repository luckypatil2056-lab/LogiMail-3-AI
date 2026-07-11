// ======================================
// LogiMail AI Dashboard JavaScript
// ======================================


let priorityChart;
let sentimentChart;
let categoryChart;



document.addEventListener(
    "DOMContentLoaded",
    function () {

        loadDashboardStats();

        loadEmails();


        const searchBox =
            document.getElementById(
                "searchBox"
            );


        if (searchBox) {

            searchBox.addEventListener(
                "keyup",
                function () {

                    loadEmails(
                        searchBox.value
                    );

                }
            );

        }

    }
);





// ======================================
// Load Dashboard Statistics
// ======================================


async function loadDashboardStats() {


    try {


        const response =
            await fetch(
                "/dashboard/stats"
            );


        const data =
            await response.json();



        document.getElementById(
            "totalEmails"
        ).innerText =
            data.total_emails;



        document.getElementById(
            "highPriority"
        ).innerText =
            data.high_priority;



        document.getElementById(
            "pendingReply"
        ).innerText =
            data.pending_reply;



        document.getElementById(
            "negativeSentiment"
        ).innerText =
            data.negative_sentiment;



        document.getElementById(
            "shipmentDelays"
        ).innerText =
            data.shipment_delays;



        document.getElementById(
            "missingInformation"
        ).innerText =
            data.missing_information;



        document.getElementById(
            "completedReplies"
        ).innerText =
            data.completed_replies;



        document.getElementById(
            "aiConfidence"
        ).innerText =
            data.average_confidence;



        createCharts(data);


    }


    catch(error) {


        console.error(
            "Dashboard loading error:",
            error
        );

    }

}









// ======================================
// Create Charts
// ======================================


function createCharts(data) {


    createPriorityChart(
        data.priority_distribution
    );


    createSentimentChart(
        data.sentiment_distribution
    );


    createCategoryChart(
        data.category_distribution
    );

}








// ======================================
// Priority Chart
// ======================================


function createPriorityChart(data) {


    const ctx =
        document.getElementById(
            "priorityChart"
        );


    if (!ctx)
        return;



    if(priorityChart)
        priorityChart.destroy();



    priorityChart =
        new Chart(
            ctx,
            {

                type: "doughnut",


                data: {

                    labels:
                        Object.keys(data),


                    datasets: [

                        {

                            data:
                                Object.values(data)

                        }

                    ]

                },


                options: {

                    responsive:true

                }

            }

        );

}








// ======================================
// Sentiment Chart
// ======================================


function createSentimentChart(data) {


    const ctx =
        document.getElementById(
            "sentimentChart"
        );


    if(!ctx)
        return;



    if(sentimentChart)
        sentimentChart.destroy();



    sentimentChart =
        new Chart(
            ctx,
            {

                type:"pie",


                data:{


                    labels:
                        Object.keys(data),



                    datasets:[

                        {

                            data:
                                Object.values(data)

                        }

                    ]

                },


                options:{

                    responsive:true

                }

            }

        );


}








// ======================================
// Category Chart
// ======================================


function createCategoryChart(data) {


    const ctx =
        document.getElementById(
            "categoryChart"
        );



    if(!ctx)
        return;



    if(categoryChart)
        categoryChart.destroy();




    categoryChart =
        new Chart(

            ctx,

            {

                type:"bar",


                data:{


                    labels:
                        Object.keys(data),



                    datasets:[

                        {

                            label:
                            "Emails",


                            data:
                            Object.values(data)

                        }

                    ]

                },


                options:{


                    responsive:true,


                    scales:{


                        y:{


                            beginAtZero:true


                        }


                    }


                }

            }

        );

}









// ======================================
// Load Email Cards
// ======================================


async function loadEmails(
    search=""
) {


    try {


        let url =
            "/emails";


        if(search.trim() !== "") {


            url =
            "/emails/search?q="
            +
            encodeURIComponent(search);


        }




        const response =
            await fetch(url);



        const emails =
            await response.json();



        renderEmails(emails);



    }


    catch(error) {


        console.error(
            "Email loading error:",
            error
        );


    }

}









// ======================================
// Render Email Cards
// ======================================


function renderEmails(emails) {


    const container =
        document.getElementById(
            "emailContainer"
        );



    if(!container)
        return;



    container.innerHTML = "";



    emails.slice(0,12)
    .forEach(

        email => {


            container.innerHTML += `


<div class="col-md-4">


<div class="card shadow-sm h-100">


<div class="card-body">


<h5>

${email.subject || "No Subject"}

</h5>


<hr>



<p>

<b>Customer:</b>

${email.customer_name || "-"}

</p>



<p>

<b>Category:</b>

<span class="badge bg-primary">

${email.category || "-"}

</span>

</p>



<p>

<b>Priority:</b>

${email.priority || "-"}

</p>



<p>

<b>Sentiment:</b>

${email.sentiment || "-"}

</p>



<a href="/dashboard/email/${email.id}"

class="btn btn-outline-primary btn-sm">

View Report

</a>



</div>


</div>


</div>


`;

        }

    );


}