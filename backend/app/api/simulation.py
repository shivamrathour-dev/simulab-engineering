"""
Simulation API endpoints.

Thin route handlers that delegate to service layer.
"""

from fastapi import APIRouter, HTTPException
from typing import Union

from app.schemas.simulation import (
    DCMotorSimulationRequest,
    SimulationResponse,
    ErrorResponse
)
from app.services.simulation_service import simulate_dc_motor_open_loop

router = APIRouter()


@router.post(
    "/simulation/dc-motor/open-loop",
    response_model=Union[SimulationResponse, ErrorResponse],
    summary="Simulate DC motor open-loop",
    description="Execute open-loop DC motor simulation with specified parameters"
)
async def simulate_dc_motor_endpoint(
    request: DCMotorSimulationRequest
) -> Union[SimulationResponse, ErrorResponse]:
    """
    Execute DC motor open-loop simulation.
    
    Args:
        request: Simulation parameters and configuration
        
    Returns:
        SimulationResponse with time-series data, or ErrorResponse on failure
    """
    result = simulate_dc_motor_open_loop(request)
    
    # If error response, still return 200 with success=false
    # (Alternative: could raise HTTPException for non-validation errors)
    return result
