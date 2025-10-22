document.addEventListener("DOMContentLoaded", async ()=>{
  const draws = await getDrawHistory();
  renderDrawList(draws);
});

async function getDrawHistory(){
  const responce = await fetch("/get_all_circulation");
  const draws = await responce.json();
  return draws;
}

function renderDrawList(draws){
  const container=document.getElementById("draw-history");
  container.innerHTML="";
  draws.reverse();
  draws.forEach((draw,index)=>{
    var cols=Math.floor(Math.sqrt(draw[3].length));
    if (cols > 14) cols = 14;
    if (draw[3].length <= 14) cols = draw[3].length;
    const html=`
      <div class="draw">
        <div class="draw-header" onclick="toggleDetails(${index})">
          <div>
            <p class="fw-semibold">Тираж №${draw[0]}</p>
          </div>
          <span id="arrow-${index}" class="arrow">▼</span>
        </div>
        <div id="details-${index}" class="draw-details">
          <div class="draw-divider"></div>
          <p><strong>Дата:</strong> ${draw[2]}</p>
          <div class="draw-matrix" style="grid-template-columns: repeat(${cols}, auto);">
            ${draw[3].map(n=>`<div class='matrix-cell'>${n}</div>`).join('')}
          </div>
          <a href=/download/${draw[0]} download>
          <button class="btn-yellow" ">Скачать</button>
          </a>
          </div>
        <div class="draw-divider"></div>
      </div>
    `;
    container.innerHTML+=html;
  });
}

function toggleDetails(id){
  const details=document.getElementById(`details-${id}`);
  const arrow=document.getElementById(`arrow-${id}`);
  if(details.style.display==="block"){
    details.style.display="none";
    arrow.classList.remove("open");
  } else {
    document.querySelectorAll(".draw-details").forEach(el=>el.style.display="none");
    document.querySelectorAll(".arrow").forEach(a=>a.classList.remove("open"));
    details.style.display="block";
    arrow.classList.add("open");
  }
}

function downloadReport(id){
}