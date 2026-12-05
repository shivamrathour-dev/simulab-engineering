"""
Application configuration and computational limits.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with computational limits."""
    
    app_name: str = "SimuLab Backend API"
    version: str = "0.1.0"
    
    # Computational limits
    max_duration_s: float = 60.0
    max_samples: int = 100_000
    max_solver_steps: int = 1_000_000
    request_timeout_s: float = 30.0
    
    # Solver parameter bounds
    min_rtol: float = 1e-12
    max_rtol: float = 1e-3
    min_atol: float = 1e-15
    max_atol: float = 1e-6
    
    # CORS settings (for development)
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    
    class Config:
        env_file = ".env"


settings = Settings()
