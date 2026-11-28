from dataclasses import dataclass
import os
from pathlib import Path
import yaml
from dotenv import load_dotenv

CONFIG_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CONFIG_DIR.parent
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Credentials:
    username: str
    password: str


class Settings:
    def __init__(self, env: str = "qa"):
        self.env = env.lower()

        # Load credentials from .env
        self._credentials = {
            "standard": Credentials(
                username=os.getenv("STANDARD_USER", ""),
                password=os.getenv("STANDARD_PASSWORD", ""),
            ),
            "locked": Credentials(
                username=os.getenv("LOCKED_USER", ""),
                password=os.getenv("LOCKED_PASSWORD", ""),
            ),
            "frozen": Credentials(
                username=os.getenv("FROZEN_USER", ""),
                password=os.getenv("FROZEN_PASSWORD", ""),
            ),
        }

        if not self._credentials["standard"].username or not self._credentials["standard"].password:
            raise ValueError("Missing STANDARD_USER or STANDARD_PASSWORD in .env file")

        # Load environment settings from config/environments.yaml
        yaml_path = CONFIG_DIR / "environments.yaml"
        with open(yaml_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        if self.env not in config:
            raise ValueError(f"Environment '{self.env}' not found in environments.yaml")

        env_config = config[self.env]
        self.base_url = env_config["base_url"]
        self.login_url = env_config["login_url"]
        self.dashboard_url = env_config["dashboard_url"]
        self.timeout = int(env_config.get("timeout", os.getenv("DEFAULT_TIMEOUT", 10000)))

    def credentials_for(self, user_type: str) -> Credentials:
        key = user_type.lower().replace("_user", "")
        if key not in self._credentials:
            raise ValueError(f"Unknown user type: '{user_type}'")
        return self._credentials[key]
