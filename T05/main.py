import os
import sys
from vs.environment import Env
from exp import Explorer
from soc import Rescuer

N_AGENTES = 5


def main(vict_folder, env_folder, config_ag_folder):
    env = Env(vict_folder, env_folder)
    soc = [Rescuer(env, os.path.join(config_ag_folder, f"soc_{i}.txt")) for i in range(1, N_AGENTES + 1)]
    for i in range(1, N_AGENTES + 1):
        Explorer(env, os.path.join(config_ag_folder, f"exp_{i}.txt"), soc[0])
    for s in soc:
        s.set_rescuers(soc)
    env.run()
    por_agente = sum(len(agentes) for agentes in env.found)
    distintas = sum(1 for agentes in env.found if agentes)
    if distintas:
        print(f"Sobreposição = {por_agente} / {distintas} - 1 = {por_agente / distintas - 1:.4f}")
    return env


if __name__ == "__main__":
    config = sys.argv[1] if len(sys.argv) > 1 else "cfg"
    vict_folder = os.path.join(".", "datasets", "vict", "410v")
    env_folder = os.path.join(".", "datasets", "env", "75x75_410v")
    main(vict_folder, env_folder, os.path.join(os.getcwd(), config))
