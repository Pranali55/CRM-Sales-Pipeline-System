const API = "/api";
let token = localStorage.getItem("crm_token");
let chart;

const $ = (id) => document.getElementById(id);
function authHeaders(){ return token ? {"Authorization": `Bearer ${token}`} : {}; }
async function request(path, options={}) {
  const response = await fetch(API + path, { ...options, headers: {...authHeaders(), ...(options.headers||{})} });
  if(response.status === 204) return null;
  const data = await response.json().catch(()=>({detail:"Unexpected server response"}));
  if(!response.ok) throw new Error(data.detail || "Request failed");
  return data;
}
function showApp(){
  $("auth-panel").classList.toggle("hidden", !!token);
  $("app-panel").classList.toggle("hidden", !token);
  $("logout").classList.toggle("hidden", !token);
  if(token) loadDashboard();
}
function money(v){return new Intl.NumberFormat("en-IN",{style:"currency",currency:"INR",maximumFractionDigits:0}).format(Number(v||0));}
function formObject(form){return Object.fromEntries(new FormData(form).entries());}
async function loadDashboard(){
  try{
    const [summary, leads] = await Promise.all([request("/dashboard/summary"), request("/leads")]);
    $("total-leads").textContent=summary.total_leads;
    $("pipeline-value").textContent=money(summary.pipeline_value);
    $("won-value").textContent=money(summary.won_value);
    renderLeads(leads); renderChart(summary.stage_counts);
  }catch(e){if(e.message.toLowerCase().includes("token")||e.message==="User not found"){logout();}else alert(e.message);}
}
function renderLeads(leads){
  $("lead-rows").innerHTML="";
  leads.forEach(lead=>{
    const tr=document.createElement("tr");
    const company=document.createElement("td"); company.textContent=lead.company;
    const sub=document.createElement("span"); sub.className="sub"; sub.textContent=lead.contact_name+" · "+lead.email; company.appendChild(sub);
    const stage=document.createElement("td"); const badge=document.createElement("span"); badge.className="stage"; badge.textContent=lead.status; stage.appendChild(badge);
    const value=document.createElement("td"); value.textContent=money(lead.deal_value);
    const date=document.createElement("td"); date.textContent=lead.expected_close_date||"—";
    const actions=document.createElement("td"); actions.className="actions";
    const advance=document.createElement("button"); advance.textContent="Next stage"; advance.onclick=()=>advanceLead(lead);
    const del=document.createElement("button"); del.textContent="Delete"; del.className="danger"; del.onclick=()=>deleteLead(lead.id);
    actions.append(advance,del); tr.append(company,stage,value,date,actions); $("lead-rows").appendChild(tr);
  });
}
const stages=["new","contacted","qualified","proposal","negotiation","won"];
async function advanceLead(lead){
  const next=stages[Math.min(stages.indexOf(lead.status)+1,stages.length-1)];
  if(lead.status==="lost"||lead.status==="won") return;
  try{await request(`/leads/${lead.id}`,{method:"PATCH",headers:{"Content-Type":"application/json"},body:JSON.stringify({status:next})});loadDashboard();}
  catch(e){alert(e.message);}
}
async function deleteLead(id){if(!confirm("Delete this lead and its activity history?"))return;try{await request(`/leads/${id}`,{method:"DELETE"});loadDashboard();}catch(e){alert(e.message);}}
function renderChart(counts){
  const labels=["new","contacted","qualified","proposal","negotiation","won","lost"];
  const values=labels.map(x=>counts[x]||0);
  if(chart)chart.destroy();
  chart=new Chart($("pipeline-chart"),{type:"doughnut",data:{labels,datasets:[{data:values}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{position:"right"}}}});
}
$("login-form").addEventListener("submit",async e=>{
  e.preventDefault();const data=formObject(e.target);
  try{const result=await request("/auth/login",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});token=result.access_token;localStorage.setItem("crm_token",token);$("auth-message").textContent="";showApp();}
  catch(err){$("auth-message").textContent=err.message;}
});
$("register-form").addEventListener("submit",async e=>{
  e.preventDefault();const data=formObject(e.target);
  try{await request("/auth/register",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});$("auth-message").textContent="Account created. Please sign in.";e.target.reset();}
  catch(err){$("auth-message").textContent=err.message;}
});
$("lead-form").addEventListener("submit",async e=>{
  e.preventDefault();const data=formObject(e.target);data.deal_value=Number(data.deal_value||0);
  if(!data.expected_close_date)data.expected_close_date=null;
  if(!data.phone)data.phone=null;if(!data.notes)data.notes=null;
  try{await request("/leads",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)});$("lead-message").textContent="Lead added successfully.";e.target.reset();e.target.elements.source.value="Website";e.target.elements.deal_value.value="0";loadDashboard();}
  catch(err){$("lead-message").textContent=err.message;}
});
$("logout").onclick=logout;
$("refresh").onclick=loadDashboard;
$("status-filter").onchange=filterLeads;$("search").oninput=filterLeads;
async function filterLeads(){
  try{const params=new URLSearchParams();if($("status-filter").value)params.set("status",$("status-filter").value);if($("search").value)params.set("search",$("search").value);
    renderLeads(await request("/leads?"+params.toString()));}catch(e){console.error(e);}
}
function logout(){token=null;localStorage.removeItem("crm_token");showApp();}
showApp();
