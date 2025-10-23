# train_rl_agent.py
"""
Main script to train a Reinforcement Learning agent for Clash Royale.
"""

import os

import torch
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import CheckpointCallback

# --- Configuration ---
TENSORBOARD_LOG_DIR = "./tensorboard_logs/"
MODEL_SAVE_DIR = "./rl_models/"
MODEL_SAVE_PATH = os.path.join(MODEL_SAVE_DIR, "ppo_clash_royale")
SAVE_FREQ = 10000  # Save the model every 10,000 steps
TOTAL_TIMESTEPS = 1_000_000_000  # Train for a billion steps (effectively infinite)


class SimpleLogger:
    """A simple logger class for the training script."""

    def log(self, message):
        print(f"[*] {message}")

    def change_status(self, message):
        print(f"[Status] {message}")

    def show_temporary_action(self, message, action_text, callback):
        print(f"[Action Required] {message}")
        # In a real training scenario, this part should be automated or handled
        # before starting the script. We assume the user has the setup ready.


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
    Main function to initialize the environment, agent, and start the training loop.
    """
    print("Reinforcement Learning Agent Training Script")

    # 1. Get the emulator controller
    emulator = get_emulator_controller()
    if emulator is None:
        print("Exiting due to emulator connection failure.")
        return

    # 2. Create the custom RL environment
    try:
        from pyclashbot.rl_environment.environment import ClashRoyaleEnv

        env = ClashRoyaleEnv(emulator=emulator)
        print("Clash Royale RL environment created.")
    except Exception as e:
        print(f"[ERROR] Failed to create ClashRoyaleEnv: {e}")
        return

    # 3. Setup directories for logs and models
    os.makedirs(TENSORBOARD_LOG_DIR, exist_ok=True)
    os.makedirs(MODEL_SAVE_DIR, exist_ok=True)

    # 4. Define and initialize or load the PPO model
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")

    if os.path.exists(f"{MODEL_SAVE_PATH}.zip"):
        print("Loading existing model...")
        model = PPO.load(MODEL_SAVE_PATH, env=env)
        print("Model loaded.")
    else:
        print("Creating a new model...")
        model = PPO(
            "CnnPolicy",
            env,
            verbose=1,
            tensorboard_log=TENSORBOARD_LOG_DIR,
            device=device,
            n_steps=2048,  # Number of steps to run for each environment per update
            batch_size=64,  # Minibatch size
            n_epochs=10,  # Number of epochs when optimizing the surrogate loss
            gamma=0.99,  # Discount factor
        )
        print("New model created.")

    # 5. Set up the callback for saving the model
    checkpoint_callback = CheckpointCallback(
        save_freq=SAVE_FREQ,
        save_path=MODEL_SAVE_DIR,
        name_prefix="ppo_clash_royale",
    )

    # 6. Start the training
    print("Starting training... (Press Ctrl+C to stop)")
    try:
        model.learn(
            total_timesteps=TOTAL_TIMESTEPS,
            callback=checkpoint_callback,
            reset_num_timesteps=False,  # Important for continuing training
        )
    except KeyboardInterrupt:
        print("Training interrupted. Saving final model...")
        model.save(MODEL_SAVE_PATH)
        print("Model saved. Exiting.")
    except Exception as e:
        print(f"An error occurred during training: {e}")
        print("Saving final model before exiting...")
        model.save(MODEL_SAVE_PATH)
        print("Model saved. Exiting.")


if __name__ == "__main__":
    main()
