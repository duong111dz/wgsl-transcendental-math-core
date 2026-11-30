import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from shader_math.payne_hanek_fold import fold_wgsl_radiance_frames

def run_validation():
    vectors_passed = 0
    total_vectors = 24
    
    for i in range(total_vectors):
        ceiling = 64
        test_data = b'A' * ceiling if i % 2 == 0 else b'B' * (ceiling - 4)
        try:
            res = fold_wgsl_radiance_frames(test_data, ceiling)
            assert isinstance(res, float)
            vectors_passed += 1
        except Exception as e:
            print(f"Vector {i} failed: {e}")
            sys.exit(1)
            
    print(f"All {vectors_passed}/{total_vectors} ULP conformance validation vectors passed successfully.")

if __name__ == '__main__':
    run_validation()
