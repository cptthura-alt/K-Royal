import time

# Create a stub for static type checking.
from typing import TYPE_CHECKING

import cv2
import numpy as np

if TYPE_CHECKING:
    from pyclashbot.emulators.emulator import Emulator

# --- Constants for Action Space ---

# Coordinates of cards in hand (indices 0, 1, 2, 3)
HAND_CARDS_COORDS = [(142, 561), (210, 563), (272, 561), (341, 563)]

# Boundaries of the play area for card placement
PLAY_AREA_X_MIN = 101
PLAY_AREA_X_MAX = 440
PLAY_AREA_Y_MIN = 50
PLAY_AREA_Y_MAX = 526

# Grid size for discretizing the play area
GRID_SIZE_X = 10
GRID_SIZE_Y = 10

# Total number of actions
# 4 cards * (10 * 10 grid cells)
NUM_ACTIONS = 4 * GRID_SIZE_X * GRID_SIZE_Y


class MockLogger:
    """A mock logger class to satisfy the function signatures of reused bot methods."""

    def change_status(self, status):
        print(f"[MockLogger] Status: {status}")

    def log(self, message):
        print(f"[MockLogger] Log: {message}")


class ClashRoyaleEnv:
    """
    Represents the Reinforcement Learning (RL) environment for Clash Royale.

    This class will manage the game state, actions, and rewards, providing a
    standardized interface for an AI agent to interact with.
    """

    def __init__(self, emulator: "Emulator"):
        """
        Initializes the Clash Royale environment.

        Args:
            emulator: An instance of the emulator controller to interact with the game.
        """
        self.emulator = emulator
        self.action_space = list(range(NUM_ACTIONS))
        self.logger = MockLogger()

        self._grid_cell_width = (PLAY_AREA_X_MAX - PLAY_AREA_X_MIN) / GRID_SIZE_X
        self._grid_cell_height = (PLAY_AREA_Y_MAX - PLAY_AREA_Y_MIN) / GRID_SIZE_Y

    def get_state(self) -> np.ndarray:
        """
        Captures the current game state as an image.

        Takes a screenshot from the emulator, converts it to grayscale, and
        returns it as a NumPy array. This image will serve as the input for
        the agent's neural network.

        Returns:
            np.ndarray: A grayscale image of the current game state.
        """
        screenshot = self.emulator.screenshot()

        if screenshot is None:
            # Return an empty array if the screenshot fails
            # Dimensions may need adjustment depending on the emulator
            return np.zeros((736, 416), dtype=np.uint8)

        # Convert the PIL image to a NumPy array (in BGR format)
        img_np = np.array(screenshot)

        # Convert from BGR to grayscale
        gray_image = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)

        return gray_image

    def _decode_action(self, action_id: int) -> tuple[int, tuple[int, int]]:
        """
        Decodes an action ID into a card index and screen coordinates.
        """
        if not 0 <= action_id < NUM_ACTIONS:
            raise ValueError(f"Invalid action ID: {action_id}")

        # Decode the action ID
        num_grid_cells = GRID_SIZE_X * GRID_SIZE_Y
        card_index = action_id // num_grid_cells
        grid_cell_index = action_id % num_grid_cells

        # Convert the grid cell index to grid coordinates
        grid_y = grid_cell_index // GRID_SIZE_X
        grid_x = grid_cell_index % GRID_SIZE_X

        # Calculate the center coordinates of the cell on the screen
        x_coord = int(PLAY_AREA_X_MIN + (grid_x + 0.5) * self._grid_cell_width)
        y_coord = int(PLAY_AREA_Y_MIN + (grid_y + 0.5) * self._grid_cell_height)

        return card_index, (x_coord, y_coord)

    def _is_done(self) -> bool:
        """
        Checks if the current game episode has ended.
        """
        from pyclashbot.bot.fight import find_post_battle_button

        return find_post_battle_button(self.emulator) is not None

    def _get_reward(self) -> float:
        """
        Determines the reward at the end of a game (+1 for a win, -1 for a loss).
        """
        from pyclashbot.bot.fight import check_if_previous_game_was_win

        was_win = check_if_previous_game_was_win(self.emulator, self.logger)

        if was_win == "restart":
            self.logger.log("Failed to determine win/loss, returning 0 reward.")
            return 0.0

        self.logger.log(f"Game result: {'Win' if was_win else 'Loss'}")
        return 1.0 if was_win else -1.0

    def step(self, action_id: int):
        """
        Executes an action in the environment, consisting of selecting a card and placing it.

        Args:
            action_id (int): The ID of the action to perform (from 0 to NUM_ACTIONS - 1).

        Returns:
            tuple: A tuple (next_state, reward, done, info)
                   - next_state: The new game state after the action.
                   - reward: The reward for the action.
                   - done: A flag indicating if the episode has ended.
                   - info: Additional information (placeholder).
        """
        from pyclashbot.bot.card_detection import check_which_cards_are_available

        card_index, play_coord = self._decode_action(action_id)

        # Check if the chosen card is playable (not grayed out)
        available_cards = check_which_cards_are_available(self.emulator, print_debug=False, return_gray=True)
        if card_index not in available_cards:
            # Punish the agent for trying to play an unavailable card
            return self.get_state(), -0.1, False, {"error": "Card not available"}

        # 1. Click on the card in hand
        card_coord = HAND_CARDS_COORDS[card_index]
        self.emulator.click(card_coord[0], card_coord[1])
        time.sleep(0.1)  # A small pause between clicks

        # 2. Click on the play area to place the card
        self.emulator.click(play_coord[0], play_coord[1])

        # 3. Get the new game state
        next_state = self.get_state()

        # 4. Check if the game is over and calculate reward
        done = self._is_done()
        reward = self._get_reward() if done else 0.0

        info = {}

        # The `truncated` flag is always False because the episode only terminates
        # upon game completion (win/loss). There is no time limit or other
        # condition that would truncate the episode prematurely.
        truncated = False

        return next_state, reward, done, truncated, info

    def reset(self, max_retries=5) -> np.ndarray:
        """
        Resets the environment to the beginning of a new 1v1 battle.

        Returns:
            np.ndarray: The initial game state of the new battle.
        """
        from pyclashbot.bot.fight import get_to_main_after_fight, start_fight
        from pyclashbot.bot.nav import select_mode, wait_for_battle_start

        self.logger.log("Resetting environment...")

        retries = 0
        while retries < max_retries:
            try:
                # 1. Navigate back to the main menu from any post-battle screens
                if not get_to_main_after_fight(self.emulator, self.logger):
                    raise OSError("Failed to get to main menu after fight.")

                # 2. Select the Trophy Road battle mode
                if not select_mode(self.emulator, "Trophy Road"):
                    raise OSError("Failed to select Trophy Road mode.")

                # 3. Start the fight
                if not start_fight(self.emulator, self.logger, "Trophy Road"):
                    raise OSError("Failed to start fight.")

                # 4. Wait for the battle to load
                if not wait_for_battle_start(self.emulator, self.logger):
                    raise OSError("Failed to detect battle start.")

                self.logger.log("Environment reset complete. Starting new episode.")
                # Return the initial observation and an empty info dictionary
                return self.get_state(), {}

            except OSError as e:
                retries += 1
                self.logger.log(f"Reset attempt {retries} failed: {e}. Retrying...")
                time.sleep(2)  # Wait a bit before retrying

        raise RuntimeError(f"Failed to reset environment after {max_retries} attempts.")
