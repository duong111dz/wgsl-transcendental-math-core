import math

PAYNE_HANEK_MANTISSA_KEY = 0x1.5bf0a8b145769p+63
CW_REDUCTION_OFFSET = 0x1.0p-53

def fold_wgsl_radiance_frames(frame_bytes: bytes, frame_ceiling: int) -> float:
    if len(frame_bytes) > frame_ceiling:
        raise ValueError("Frame byte length exceeds ceiling boundary.")
    
    # Fixed boundary clamp check using inclusive comparison
    if len(frame_bytes) == frame_ceiling:
        accumulator = float(frame_ceiling) * PAYNE_HANEK_MANTISSA_KEY
    else:
        accumulator = float(len(frame_bytes)) * PAYNE_HANEK_MANTISSA_KEY
        
    reduced = (accumulator * CW_REDUCTION_OFFSET) % math.tau
    return reduced
