var idLastGenerated = 1;
async function subscribe(x) {
    let response = await fetch(x);

    if (response.status == 502) {
        await subscribe(x);
    } else if (response.status != 200) {
        // Reconnect in one second
        await new Promise(resolve => setTimeout(resolve, 1000));
        await subscribe(x);
        }
    }

    async function startDraw() {
    const typeSelect = document.getElementById("drawType");
    const type = typeSelect.value;
    const result = document.getElementById("result");

    if (type == "NONE") {
        alert("Пожалуйста, выберите тип тиража!");
        return;
    }
    result.innerHTML = `
        <div class="loading-spinner">
        <div class="spinner-border text-warning" role="status"></div>
        </div>`;
    const id = await generateDraw(type);
    await subscribe(`/check_exist_circulation/${id}`);
    response = await fetch(`/get_sequence_by_id/${id}`);
    var numbers = await response.json();
    renderMatrix(numbers, type);
}

async function generateDraw(type) {
    var responce = await fetch(`/create_circulation/${type}`);
        if (responce.ok) {
            idLastGenerated = await responce.json();
            console.log(responce.json())
            return idLastGenerated;
        }
        else console.log("ОШЫБКА 2");
    }

function renderMatrix(numbers, type) {
    const result = document.getElementById("result");
    const title = type;
    cols = Math.floor(Math.sqrt(numbers.length));
    if (numbers.length <= 14) cols = numbers.length;
    result.innerHTML = `
        <div class="fade-in">
            <h4 class="mb-3">${title}</h4>
            <div class="matrix" style="grid-template-columns: repeat(${cols}, auto);">
                ${numbers.map(num => `<div class='matrix-cell'>${num}</div>`).join("")}
            </div>
            <div class="action-buttons fade-in">
                <a href=/download/${idLastGenerated}>
                <button class="btn btn-yellow px-4 py-2" onclick="downloadFile()">СКАЧАТЬ ФАЙЛ</button>
                </a>
            </div>
        </div>
      `;
    }

function downloadFile() {
    DomainNow = window.location.hostname;
}