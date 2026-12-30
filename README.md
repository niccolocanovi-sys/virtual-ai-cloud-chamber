TRY THE WEB DEMO:   [Click here to try](https://niccolocanovi-sys.github.io/virtual-ai-cloud-chamber/cloud_chamber_js/)

CLOUD CHAMBER SIMULATION IN PYTHON WITH CNN

This scrpt tries to simulate a cloud chamber, generating 4 types of particles, that are possible to see in a black window where will appear the tracks. After that a neural network will tell you the type of the particle generated in order to the track you have seen.

WHAT THE PROGRAM CAN DO

This programme can: 

1) generate randomly a particle tracks, choosing between alpha particles,
electrons, positrons, and muons, with background noise, made by a random number of white dots.
2) recognise the particles generated, using a pre-trained AI. 
3) After closing the simulation window, show a chart, with informations like the number of each type of particles generated and the percent of error of the network.

LIMITATIONS OF THIS PROGRAMME

The limitations of this simulation are:

1) It's programmed to generate only four types of particles, so isn't possible to see gamma rays, protons.... (the particles that is able to generate are written in the first point of the previous section)
2) The alpha particles are generated starting always in the same point of the window, what that change is the degree of the tracks (degrees from 0° to 360°), in order to simulate an alpha particles generator
3) Positrons and electrons tracks are practically spirals, due to simplify the programme, that's just a way of learning. So there isn't scattering, that might be implemented in next versions.
4) The AI may make some mistakes, because is a little neural network and it's not a big LLM like ChatGPT or an advanced image classifier.
Especially positrons and electrons, because of the opposite direction of rotation with the same shape.
5) This script uses a temporary file that is overwritten anytime SPACE button is pressed. This file is generated automatically at the beginning of the simulation, and it's used to transfer the screenshot to the CNN. So the programme here is less quick, because it has to write on the hard disk and load from it for every key press. In conclusion in doesn't affect much the working in normal condition, but if you have to run the simulation several times (you can modify the script to do it automatically), this could affect the program's velocity.

REQUIREMENTS

To use this programme make sure to have installed on your PC:

 Python

These python libraries: pygame, matplotlib, tensorflow with keras (the other libraries like time, math, os and random are pre-installed with Python)

IF THE LIBRARIES ARE NOT INSTALLED, IN THE CMD FOR WINDOWS TYPE: pip install [library name]

HOW TO RUN  AND USE THE PROGRAMME

Open the file with your code editor, then run the programme. After doing that, you'll see a black pygame window, that is the place where the tracks will be generated. Press SPACE key to generate a track. The programme has a delay just after the generation, so wait 1 second before pressing again (the programme will work normally also if you press without waiting for the delay, and it will get the triggers in a event queue, so you'll see a particle that's been generated before the current pressing). After this delay the window will be fill black. You can generate as many particles as you want. Press the X button on the right top of the window to close the simulation. Then some windows will appear, showing the charts of the simulations, close these windows to end the entire simulation.

If you click on the url at the top of the README you'll be redirected to a demo website. On the left you'll see the generation button and below that two charts with numbers of particles for each type generated and kinetic energy of the particle currently generated. If you want to restart the demo just refresh the page.
