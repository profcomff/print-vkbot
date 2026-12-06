from pydantic import ConfigDict, Field, PostgresDsn, SecretStr
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Environment secrets
    BOT_TOKEN: str
    DB_DSN: PostgresDsn
    # Environment variables
    GROUP_ID: str
    MARKETING_URL: str
    PRINT_API_TOKEN: SecretStr = Field(min_length=1)
    PRINT_URL: str
    PRINT_URL_QR: str
    # Hardcode settings
    API_VERSION: str = '5.131'

    model_config = ConfigDict(case_sensitive=True, env_file=".env", extra="allow")

    def print_headers(self, actor_id: int) -> dict[str, str]:
        return {'Authorization': self.PRINT_API_TOKEN.get_secret_value(), 'X-Print-Actor': str(actor_id)}

    @property
    def db_url(self) -> str:
        url = str(self.DB_DSN)
        if self.DB_DSN.scheme == 'postgresql':
            return url.replace('postgresql://', 'postgresql+psycopg2://', 1)
        return url


settings = Settings()
