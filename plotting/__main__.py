from plotting.sim_loader import SimLoader


def main():
    loader = SimLoader("logs", "mapping")

    print(loader.read_env())

if __name__ == "__main__":
    main()
