import os

def create_structure():
    # Base directory
    base = "blood-cell-video-extrapolation"
    
    # All directories to create
    dirs = [
        "config",
        "src/simulator",
        "src/optical_flow", 
        "src/extrapolation",
        "src/evaluation",
        "src/utils",
        "data/raw",
        "data/processed/optical_flow",
        "data/processed/trajectories", 
        "data/processed/extrapolated",
        "data/results",
        "experiments/wp2_data_generation",
        "experiments/wp3_optical_flow",
        "experiments/wp4_extrapolation", 
        "scripts",
        "external/OpenRBC",
        "external/brox_optical_flow"
    ]
    
    # All files to create
    files = [
        "README.md",
        "requirements.txt", 
        "setup.py",
        ".gitignore",
        "config/__init__.py",
        "config/simulation_config.yaml",
        "config/optical_flow_config.yaml", 
        "config/extrapolation_config.yaml",
        "src/__init__.py",
        "src/simulator/__init__.py",
        "src/simulator/openrbc_wrapper.py",
        "src/simulator/data_generator.py",
        "src/optical_flow/__init__.py",
        "src/optical_flow/tvl1_flow.py",
        "src/optical_flow/brox_flow.py",
        "src/optical_flow/flow_extractor.py",
        "src/optical_flow/flow_visualizer.py",
        "src/extrapolation/__init__.py", 
        "src/extrapolation/trajectory_tracker.py",
        "src/extrapolation/parametric_models.py",
        "src/extrapolation/motion_predictor.py",
        "src/extrapolation/frame_synthesizer.py",
        "src/evaluation/__init__.py",
        "src/evaluation/metrics.py",
        "src/evaluation/comparator.py",
        "src/evaluation/visualizer.py",
        "src/utils/__init__.py",
        "src/utils/data_loader.py", 
        "src/utils/image_utils.py",
        "src/utils/logger.py",
        "experiments/wp2_data_generation/generate_sequences.py",
        "experiments/wp3_optical_flow/extract_flow.py",
        "experiments/wp3_optical_flow/visualize_flow.py",
        "experiments/wp4_extrapolation/run_extrapolation.py",
        "experiments/wp4_extrapolation/evaluate_results.py",
        "scripts/run_full_pipeline.py"
    ]
    
    # Create base directory
    os.makedirs(base, exist_ok=True)
    
    # Create all directories
    for dir_path in dirs:
        os.makedirs(os.path.join(base, dir_path), exist_ok=True)
        
    # Create all files
    for file_path in files:
        full_path = os.path.join(base, file_path)
        with open(full_path, 'w') as f:
            f.write("")  # Create empty file
            
    print("Project structure created successfully!")

if __name__ == "__main__":
    create_structure()