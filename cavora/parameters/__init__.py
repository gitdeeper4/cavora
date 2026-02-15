"""
Three-dimensional parameters for cave passage analysis.
Includes V (structural integrity), L (hydrological flux), and F (sedimentary memory).
"""

from cavora.parameters.vertical_passage import VerticalPassage
from cavora.parameters.lateral_conduit import LateralConduit
from cavora.parameters.flowstone_deposition import FlowstoneDeposition
from cavora.parameters.coupling_dynamics import CouplingDynamics

__all__ = [
    'VerticalPassage',
    'LateralConduit',
    'FlowstoneDeposition',
    'CouplingDynamics'
]
