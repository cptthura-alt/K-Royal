# play_with_agent.py
"""
Main script to run a pre-trained Reinforcement Learning agent to play Clash Royale.
"""

import os

import torch
from stable_baselines3 import PPO

# --- Configuration ---
MODEL_SAVE_DIR = "./rl_models/"
MODEL_PATH = os.path.join(MODEL_SAVE_DIR, "ppo_clash_royale.zip")


class SimpleLogger:
    """A simple logger class for the inference script."""

    def log(self, message):
        print(f"[*] {message}")

    def change_status(self, message):
        print(f"[Status] {message}")

    def show_temporary_action(self, message, action_text, callback):
        print(f"[Action Required] {message}")


from pyclashbot.utils.config import load_config


def get_emulator_controller():
    """
    Initializes and returns the emulator controller based on the config file.
    """
    try:
        config = load_config()
        emulator_name = config.get("emulator", "memu").lower()

        logger = SimpleLogger()

        if emulator_name == "memu":
            from pyclashbot.emulators.memu import MemuEmulatorController

            print("Connecting to MEmu emulator...")
            controller = MemuEmulatorController(logger=logger)
        elif emulator_name == "bluestacks":
            from pyclashbot.emulators.bluestacks import BlueStacksEmulatorController

            print("Connecting to BlueStacks emulator...")
            controller = BlueStacksEmulatorController(logger=logger)
        elif emulator_name == "google_play":
            from pyclashbot.emulators.google_play import GooglePlayEmulatorController

            print("Connecting to Google Play Games emulator...")
            controller = GooglePlayEmulatorController(logger=logger)
        else:
            raise ValueError(f"Unsupported emulator: {emulator_name}")

        print("Successfully connected to emulator.")
        return controller
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred while connecting to the emulator: {e}")
        return None


def main():
    """
    Main function to load the agent and run the gameplay loop.
    """
    print("Starting Clash Royale RL Agent...")

    # 1. Check if the trained model exists
    if not os.path.exists(MODEL_PATH):
        print(f"[ERROR] Trained model not found at '{MODEL_PATH}'")
        print("Please ensure you have a trained model file (ppo_clash_royale.zip) in the 'rl_models' directory.")
        return

    # 2. Get the emulator controller
    emulator = get_emulator_controller()
    if emulator is None:
        print("Exiting due to emulator connection failure.")
        return

    # 3. Create the custom RL environment
    try:
        from pyclashbot.rl_environment.environment import ClashRoyaleEnv

        env = ClashRoyaleEnv(emulator=emulator)
        print("Clash Royale RL environment created.")
    except Exception as e:
        print(f"[ERROR] Failed to create ClashRoyaleEnv: {e}")
        return

    # 4. Load the pre-trained PPO model
    print(f"Loading model from {MODEL_PATH}...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = PPO.load(MODEL_PATH, device=device)
    print("Model loaded successfully.")

    # 5. Run the gameplay loop
    print("Starting gameplay loop... (Press Ctrl+C to stop)")
    try:
        while True:
            obs, _ = env.reset()
            done = False
            while not done:
                # Use deterministic=True for the agent to pick the best-known action
                action, _states = model.predict(obs, deterministic=True)
                obs, reward, done, truncated, info = env.step(action)
    except KeyboardInterrupt:
        print("\nGameplay interrupted by user. Exiting.")
    except Exception as e:
        print(f"\nAn error occurred during gameplay: {e}")


if __name__ == "__main__":
    main()
