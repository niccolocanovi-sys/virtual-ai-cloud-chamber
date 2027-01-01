//attacchiamo il canva creato nel file html allo script js
const canvas = document.getElementById("display");
//diciamo su che "contesto" operiamo con il canva, di solito abbreviato ctx
const ctx = canvas.getContext("2d");

const model_paragraph = document.getElementById("model_status");
const prediction_paragraph = document.getElementById("prediction_result");

const magnetic_field = 0.05;

//caratteristiche delle particelle: [0] carica , [1] massa relativa
let alpha = [2, 7300];
let electron = [-1, 1];
let positron = [1, 1];
let muon = [-1, 200];

const background_noise = Math.floor(Math.random() * 100) + 1; 

let display_x = canvas.width;
let display_y = canvas.height;

box_side = 600;


let particles_generated_number = [0, 0, 0, 0];
const ParticlesChart = new Chart(document.getElementById("number of particles"), {
        type : "bar",
        data : {
                labels : ["ALPHA", "MUON", "ELECTRON", "POSITRON"],
                datasets : [{
                        label : "number of particles",
                        data : particles_generated_number,
                }],
        }
});

let event_labels = [];
let kinetic_energies = [];

const PhysicChart = new Chart(document.getElementById("physical values"), {
        type : "line",
        data : {
                labels : event_labels,
                datasets : [{
                        label : "Kinetic Energy",
                        data : kinetic_energies,
                        //mettiamo una leggera curvatura della linea del grafico
                        tension: 0.2

                }]
        }
});

let onnxSession = null;

async function load_model(){
        model_paragraph.textContent = "LOADING MODEL"
        prediction_paragraph.textContent = "PREDICTION NOT AVAILABLE YET, WAIT UNTIL THE MODEL IS LOADED OR TRY WITHOUT THE AI NETWORL"

        try{
              onnxSession = await ort.InferenceSession.create("./cloud_chamber_model.onnx");  
              model_paragraph.textContent = "MODEL LOADED SUCCESSFULLY";
              prediction_paragraph.textContent = "GENERATE A PARTICLE TO PREDICT";
        }
        catch (err){
                console.error(err);
                model_paragraph.textContent = "ERROR LOADING MODEL"

        }
}

function showNoise(background_noise){
        point_list = []
        const point_number = Math.floor(Math.random() * (background_noise * 100)) + 1;     
        
        //prendiamo i pixel della pagina
        let imgData = ctx.getImageData(0, 0, display_x, display_y);
        //così acquisiamo tutti i dati dei colori
        let pixel = imgData.data;
        
        for (let i = 0; i < point_number; i++){
        let noise_point_x = Math.floor(Math.random() * display_x); 
        let noise_point_y = Math.floor(Math.random() * display_y); 
        let coordinates_list = []
        coordinates_list.push(noise_point_x, noise_point_y)

        point_list.push(coordinates_list)

        //il disegno a schermo si compone di 3 fasi
        //1) acquisire i dati correnti dei pixel, fatto prima del for
        //2) modificarli in memoria con gli indici
        //3) stamparli sostituendoli solo alla fine (fuori dal for)


        // Formula fissa: (y * larghezza_schermo + x) * 4
        //si usa questa formula perchè in js si usa invece che una matrice come in python 
        //un array ad una dimensione in cui ci sono "pacchetti" di 4 indici che rappresentano colore e opacità
        let indice = (noise_point_y * display_x + noise_point_x) * 4;

        pixel[indice]     = 255; // R (Rosso: 0-255)
        pixel[indice + 1] = 255; // G (Verde: 0-255)
        pixel[indice + 2] = 255; // B (Blu: 0-255)
        pixel[indice + 3] = 255; // Alpha (Opacità: 0 = invisibile, 255 = solido)


    
}

        
        //rimandiamo i pixel modificati allo schermo, con le coordinate x e y (0, 0) per dire alla pagina di mettere
        //tutto il vettore a partire da quel punto
        ctx.putImageData(imgData, 0, 0);
    
}

function showAlpha(){
        //valore indicativo per la simulazione, non correlato alla generazione della particella a schermo
        let velocity = Math.random() * (2.5 - 1.5) +1.5;
        let energy = [];
        let hypotenuse = 5;
        let start_x = 70; 
        let start_y = 533; 
        let angle = Math.floor(Math.random() * 361) * (Math.PI / 180);
        
        let start_point = [];
        start_point.push(start_x);
        start_point.push(start_y);
        
        let dx = Math.cos(angle) * hypotenuse;
        let dy = Math.sin(angle) * hypotenuse;

        //formula fissa: Math.floor(Math.random() * (max - min + 1)) + min;
        let trail_lenght = Math.floor(Math.random() * ((display_y * 0.18) - (display_y * 0.14) + 1)) + (display_y * 0.14);
        let n_cycles = Math.floor(trail_lenght / hypotenuse);

        let trail_width = Math.floor(display_y * 0.007);

        for (let k = 0; k < n_cycles; k++){
                let old_x = start_x;
                let old_y = start_y;

                start_x = start_x + dx;
                start_y = start_y + dy;
                
                //il disegno è composto da 4 parti, qui diciamo che vogliamo fare una nuova linea per non riattaccarsi ad eventuali precedenti
                ctx.beginPath();
                //mettiamo il cursore nel punto di partenza
                ctx.moveTo(old_x, old_y);
                //impostiamo la linea
                ctx.lineTo(start_x, start_y);
                //impostiamo il colore della linea
                ctx.strokeStyle = "white";
                ctx.lineWidth = trail_width;
                //mandiamo a schermo 
                ctx.stroke();

                let energy_for_step = 0.5 * alpha[1] * (velocity ** 2);
                energy.push(energy_for_step);
                velocity = velocity * 0.85;
        }
        particles_generated_number[0]++;
        showNoise(background_noise)

        return { energy, start_point };        

}

function showMuon(){
        //valore indicativo per la simulazione
        let velocity = 15;
        let energy = [];
        let hypotenuse = 5; 
        let start_x = Math.floor(Math.random() * (1000 - 50 + 1)) + 50;
        let start_y = 0; 

        let start_point = [];
        start_point.push(start_x);
        start_point.push(start_y);

        let angle = Math.floor(Math.random() * (135 - 45 + 1)) + 45;

        if (angle === 90){
                s = Math.floor(Math.random() * 2);
                if (s === 0){
                        angle = 89
                }
                else{
                        angle = 91
                }
        }

        angle = angle * (Math.PI / 180);
        let tangent_angle = Math.tan(angle);

        let dx = Math.cos(angle) * hypotenuse;
        let dy = Math.sin(angle) * hypotenuse;

        let trail_lenght = Math.sqrt((display_y ** 2) + (display_y / tangent_angle) ** 2);
        let n_cycles = Math.floor(trail_lenght / hypotenuse);

        for (let j = 0; j < n_cycles; j++){
                let old_x = start_x;
                let old_y = start_y;

                start_x = start_x + dx;
                start_y = start_y + dy;

                ctx.beginPath();
                ctx.moveTo(old_x, old_y);
                ctx.lineTo(start_x, start_y);
                ctx.strokeStyle = "white";
                ctx.lineWidth = 1;
                ctx.stroke();

                let energy_for_step = 0.5 * muon[1] * (velocity ** 2);
                energy.push(energy_for_step);
        }
        particles_generated_number[1]++;
        showNoise(background_noise)

        return { energy, start_point };
}

function showChargedParticle(){

        let trail_color = 100;

        let energy = [];
        let scale = display_y / 700.0;

        let second_choice = Math.floor(Math.random() * 2);
        let step_lenght = 5;

        let trail_lenght = Math.floor(Math.random() * (1200 * scale - 800 * scale + 1)) + 800 * scale;
        let start_x = Math.floor(Math.random() * (display_x * 0.80 - display_x * 0.20)) + display_x * 0.2;
        let start_y = Math.floor(Math.random() * (display_y * 0.80 - display_y * 0.20)) + display_y * 0.2;
        let velocity = Math.random() * (8 - 4) + 4;
        let angle = (Math.random() * (360 - 0) + 0) * (Math.PI / 180);

        let start_point = [];
        start_point.push(start_x);
        start_point.push(start_y);
        //if (second_choice === 0){
        //        let selection_charged = "electron";
        //}
        //else if (second_choice === 1){
        //        let selection_charged = "positron";
        //}

        let n_cycles = Math.floor(trail_lenght / step_lenght);

        for (let l = 0; l < n_cycles; l++){
                let old_x = start_x;
                let old_y = start_y;

                let dx = Math.cos(angle) * step_lenght;
                let dy = Math.sin(angle) * step_lenght;

                start_x = old_x + dx; 
                start_y = old_y + dy; 

                velocity = velocity * 0.995;

                if (second_choice === 0){
                        let curvature_radius = (electron[1] * velocity) / (magnetic_field * Math.abs(electron[0])) * scale;
                        let step_deviation = step_lenght / curvature_radius;
                        angle = angle + step_deviation;
                        
                }
                else if (second_choice === 1){
                        let curvature_radius = (positron[1] * velocity) / (magnetic_field * Math.abs(positron[0])) * scale;
                        let step_deviation = step_lenght / curvature_radius;
                        angle = angle - step_deviation;
                }

                ctx.beginPath();
                ctx.moveTo(old_x, old_y);
                ctx.lineTo(start_x, start_y);
                ctx.strokeStyle = `rgb(${trail_color}, ${trail_color}, ${trail_color})`;
                ctx.lineWidth = 1;
                ctx.stroke();

                //in questo caso possiamo usare indifferentemente il nome della lista per acquisire la massa, dato che è ugual per entrambe
                let energy_for_step = 0.5 * electron[1] * (velocity ** 2);
                energy.push(energy_for_step);
                
                if (trail_color < 255){
                        trail_color = trail_color + 1;
                }

        }
        if (second_choice === 0){
                particles_generated_number[2]++
        }
        if (second_choice === 1){
                particles_generated_number[3]++
        }
        showNoise(background_noise)

        return { energy, start_point };
}

function getParticleBox(start_point, box_side) {
  const half = box_side / 2;

  const width = Math.min(box_side, canvas.width);
  const height = Math.min(box_side, canvas.height);

  let x = start_point[0] - half;
  let y = start_point[1] - half;

  x = Math.max(0, Math.min(x, canvas.width - width));
  y = Math.max(0, Math.min(y, canvas.height - height));

  return { x, y, width, height };
}




function resizeImage(box){
        const tempCanvas = document.createElement("canvas");
        tempCanvas.width = 256;
        tempCanvas.height = 256;
        const tempCtx = tempCanvas.getContext("2d");
        tempCtx.fillStyle = "black";
        tempCtx.fillRect(0, 0, 256, 256);

        tempCtx.drawImage(
                canvas,
                box.x, box.y, box.width, box.height,
                0, 0, 256, 256
        );        

        
        const imageData = tempCtx.getImageData(0, 0, 256, 256);
        const pixels =imageData.data;
        return pixels
}

function createTensor(pixels){
        const height = 256;
        const width = 256;
        const channels = 3;

        const inputData = new Float32Array(1 * height * width * channels);


        let outIdx = 0;
        for (let lk = 0; lk < pixels.length; lk = lk + 4){
                inputData[outIdx++] = pixels[lk]  // R
                inputData[outIdx++] = pixels[lk + 1]  // G
                inputData[outIdx++] = pixels[lk + 2]  // B

        }
        const inputTensor = new ort.Tensor("float32", inputData, [1, height, width, channels]);
        return inputTensor;
}

const CLASSES = ["ELECTRON", "MUON", "ALPHA", "POSITRON"];

function_list = [showAlpha, showMuon, showChargedParticle];


async function runPrediction(inputTensor){
        const feeds = { [onnxSession.inputNames[0]] : inputTensor}
        const results = await onnxSession.run(feeds);
        const scores = results[onnxSession.outputNames[0]].data;
        
        
        const max_index = scores.indexOf(Math.max(...scores));
        const prediction_label = CLASSES[max_index] ?? `Class ${max_index}`;
        const confidence = (scores[max_index] * 100).toFixed(1);

        console.log("scores:", Array.from(scores), "max_index:", max_index);

        
        return {max_index, prediction_label, confidence};

        
}

async function main(){
        ctx.clearRect(0, 0, display_x, display_y);
        event_labels.length = 0;
        kinetic_energies.length = 0;


        let choice = Math.floor(Math.random() * function_list.length);
        let { energy, start_point } = function_list[choice](background_noise);
        
        for (let i = 0; i < energy.length; i++) {
                event_labels.push(i);
                kinetic_energies.push(energy[i]);
        }
        
        ParticlesChart.update();
        PhysicChart.update();

        if(!onnxSession){
                prediction_paragraph.textContent = "MODEL NOT AVAILABLE YET";
                return;
        }
        const box = getParticleBox(start_point, box_side)
        
        const pixels = resizeImage(box);
        const inputTensor = createTensor(pixels);
        const { prediction_label, confidence } = await runPrediction(inputTensor);
        

        prediction_paragraph.textContent = `PARTICELLA RILEVATA: ${prediction_label} (${confidence}%)`;

}

load_model();

        







