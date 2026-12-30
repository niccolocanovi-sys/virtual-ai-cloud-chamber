import pygame
from camera_a_nebbia import genera_alfa, genera_muone, genera_particella_carica, riquadro_particella

if __name__ == "__main__":
    for i in range(0, 1200):
        genera_alfa()
        rett_riquadro = riquadro_particella()
        pygame.image.save(rett_riquadro, f"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\p_alfa\traccia_{i}")


    
    genera_particella_carica()
    rett_riquadro = riquadro_particella()
    pygame.image.save(rett_riquadro, f"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\elettrone\traccia_{i}")
    for j in range(0, 1200):
        genera_muone()
        rett_riquadro = riquadro_particella()
        pygame.image.save(rett_riquadro, f"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\muone\traccia_{i}")

