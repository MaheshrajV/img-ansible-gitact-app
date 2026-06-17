async function loadData(){

const response =
await fetch("http://a1c32335085c94537b29f6e82077e3f5-491639723.ap-southeast-1.elb.amazonaws.com:5000/api/info");

const data =
await response.json();

document.getElementById("result")
.innerHTML = `

<h3>Application Information</h3>

<br>

<b>Application:</b> ${data.application}<br>
<b>Version:</b> ${data.version}<br>
<b>Environment:</b> ${data.environment}<br>
<b>Status:</b> ${data.status}<br>
<b>Timestamp:</b> ${data.timestamp}<br>

`;

}
