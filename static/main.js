
const map = L.map('map').setView([23.6850,90.3563], 7);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19}).addTo(map);

let markers = [];
const alertsList = document.getElementById('alerts');
const thresholdControl = document.getElementById('threshold');
const reloadBtn = document.getElementById('reload');

let lineChart=null, radarChart=null, stackChart=null, heatChart=null;

function createLine(labels, datasets){
  const ctx = document.getElementById('lineChart').getContext('2d');
  if(lineChart) lineChart.destroy();
  lineChart = new Chart(ctx, {type:'line', data:{labels, datasets}, options:{responsive:true}});
}

function createRadar(labels, data){
  const ctx = document.getElementById('radarChart').getContext('2d');
  if(radarChart) radarChart.destroy();
  radarChart = new Chart(ctx, {type:'radar', data:{labels, datasets:[{label:'Risk', data}]}, options:{responsive:true}});
}

function createStack(labels, datasets){
  const ctx = document.getElementById('stackChart').getContext('2d');
  if(stackChart) stackChart.destroy();
  stackChart = new Chart(ctx, {type:'line', data:{labels, datasets}, options:{responsive:true, scales:{y:{stacked:true}}}});
}

function createHeat(dataMatrix, xlabels, ylabels){
  // simple visual: render heat as colored rectangles on a canvas
  const canvas = document.getElementById('heatCanvas');
  const ctx = canvas.getContext('2d');
  const w = canvas.width = 600;
  const h = canvas.height = 180;
  const cols = xlabels.length;
  const rows = ylabels.length;
  const cellW = Math.floor(w/cols);
  const cellH = Math.floor(h/rows);
  ctx.clearRect(0,0,w,h);
  for(let r=0;r<rows;r++){
    for(let c=0;c<cols;c++){
      const v = dataMatrix[r][c] || 0;
      const alpha = Math.min(1, v/100);
      ctx.fillStyle = `rgba(220,38,38,${alpha})`;
      ctx.fillRect(c*cellW, r*cellH, cellW-2, cellH-2);
      ctx.fillStyle='rgba(0,0,0,0.6)';
      ctx.fillText(Math.round(v), c*cellW+4, r*cellH+12);
    }
  }
}

function fetchData(){
  fetch('/api/data').then(r=>r.json()).then(payload=>{
    // map markers
    markers.forEach(m=>map.removeLayer(m)); markers=[];
    const locs = payload.locations || [];
    locs.forEach(l=>{
      const m = L.circleMarker([l.lat, l.lon], {radius:6}).addTo(map);
      m.bindPopup(`<b>${l.name}</b><br/>Risk: ${Math.round(l.risk)}`);
      markers.push(m);
    });

    // build line chart from history - show average over locations per timestamp
    const history = payload.history || [];
    const labels = history.map(h=>new Date(h.t*1000).toLocaleTimeString());
    const pest = history.map(h=>h.pest_avg);
    const disease = history.map(h=>h.disease_avg);
    const water = history.map(h=>h.water_avg);
    const market = history.map(h=>h.market_avg);
    const climate = history.map(h=>h.climate_avg);
    createLine(labels, [
      {label:'Pest', data:pest, fill:false},
      {label:'Disease', data:disease, fill:false},
      {label:'Water Stress', data:water, fill:false},
      {label:'Market', data:market, fill:false},
      {label:'Climate', data:climate, fill:false},
    ]);

    // radar - latest aggregated snapshot (take last point)
    const last = history[history.length-1] || {};
    createRadar(['Pest','Disease','জল','Market','Climate'], [last.pest_avg||0, last.disease_avg||0, last.water_avg||0, last.market_avg||0, last.climate_avg||0]);

    // stacked area datasets (use same series)
    createStack(labels, [
      {label:'Pest', data:pest, fill:'origin'},
      {label:'Disease', data:disease, fill:'origin'},
      {label:'Water Stress', data:water, fill:'origin'}
    ]);

    // heatmap: use 5 recent timestamps x 6 regions (matrix)
    const recent = history.slice(-6);
    const xlabels = recent.map(r=>new Date(r.t*1000).toLocaleTimeString());
    const ylabels = ['Region A','Region B','Region C','Region D','Region E'];
    const matrix = ylabels.map((y,ri)=> recent.map((rec,ci)=> (rec.region_vals? (rec.region_vals[ri]||0) : Math.random()*100)));
    createHeat(matrix, xlabels, ylabels);

    // alerts
    const alerts = payload.aggregated? [] : [];
    fetch('/api/alerts').then(r=>r.json()).then(list=>{
      alertsList.innerHTML='';
      list.slice(0,10).forEach(a=>{
        const li = document.createElement('li');
        li.innerText = `${new Date(a.timestamp*1000).toLocaleString()} — ${a.title} (${a.level})`;
        alertsList.appendChild(li);
      });
    });
  });
}

thresholdControl.addEventListener('input', ()=>console.log('threshold', thresholdControl.value));
reloadBtn.addEventListener('click', ()=>{ fetch('/api/alerts',{method:'GET'}).then(()=>alert('Reloaded')); });

fetchData();
setInterval(fetchData, 4000);
