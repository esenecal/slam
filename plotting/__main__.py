from plotting.plot_sim import PlotSim
from plotting.sim_loader import SimLoader


def main():
    loader = SimLoader("logs", "mapping")

    plot = PlotSim(200, loader)

    print("Begin plot")
    plot.plot_environment()
    plot.save_animation("animations", "test")
    print("End")

if __name__ == "__main__":
    main()
