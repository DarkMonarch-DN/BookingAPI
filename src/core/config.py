from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_user: str = "postgres"
    db_pass: str = "postgres"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "booking"
    # db_test_name: str = "test_booking"

    min_booking_time_minutes: int = 30

    @property
    def DB_URL(self):
        return f"postgresql+asyncpg://{self.db_user}:{self.db_pass}@{self.db_host}:{self.db_port}/{self.db_name}"

    # @property
    # def TEST_DB_URL(self):
    #     return f"postgresql://{self.db_user}:{self.db_pass}@{self.db_host}{self.db_port}/{self.db_test_name}"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
