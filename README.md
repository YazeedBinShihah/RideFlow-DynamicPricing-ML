Rideflow Dynamic Pricing 🚖
This repository contains a production-grade machine learning system designed to predict taxi trip durations and optimize dynamic pricing models using the NYC Taxi Trip Duration dataset.

🚀 The Feature: Predictive Dynamic Pricing
The core of this project is a Temporal-Spatial Pricing Engine. By accurately predicting trip durations, the system enables dynamic fare adjustments based on:

Peak-Hour Demand Analysis: Identifying time-slots where traffic density significantly increases.

Spatial Traffic Flow: Mapping NYC zones to predict congestion-related delays.

Resource Optimization: Helping fleet managers adjust pricing based on high-fidelity estimated trip times.

📈 Model Evolution: From Baseline to Production
The project followed a rigorous engineering path, moving from a basic statistical baseline to a high-performance, feature-rich solution.

1. Baseline Model (The Initial Failure)
Architecture: Simple Linear Regression.

Features Used: Relied on raw, unprocessed data including vendor_id, passenger_count, and basic coordinates (pickup_longitude, pickup_latitude, dropoff_longitude, dropoff_latitude).

Performance: The model failed to capture the non-linear nature of urban traffic:

OOB Score: -0.1450 (Model performed worse than a horizontal line).

R2 Score: -0.6262.

RMSLE: 0.6221.

MAE: 449.25 seconds (~7.5 minutes average error).

2. Final Model (The Production Solution)
Architecture: Random Forest Regressor.

Why Random Forest? It effectively handles complex interactions between spatial coordinates and time, providing much higher stability.

Performance:

OOB Score: 0.8529 (Significant improvement in model reliability).

R2 Score: 0.8469 (Explains ~85% of the variance in trip duration).

RMSLE: 0.2785 (More than 50% reduction in error).

MAE: 160.69 seconds (~2.6 minutes average error).

🛠️ Advanced Feature Engineering (The Engineering Gap)
The massive jump in performance was driven by moving away from raw identifiers and creating meaningful features that capture the "logic" of NYC traffic:

Spatial Features: Beyond raw coordinates, we implemented distance_km (Haversine distance) to quantify the actual trip length.

Granular Temporal Features: Decomposed timestamps into month_pickup, day_pickup, hour_pickup, and minute_pickup to capture rush hour cycles.

Contextual Encoding:

time_session_encoded: Categorizes time into specific sessions (e.g., Morning Rush, Overnight).

is_weekend: Captures the distinct traffic patterns between workdays and weekends.

🛠️ Technical Stack & Infrastructure
Environment: Developed via WSL2 (Ubuntu) for a Linux-native production experience.

Dependency Management: Powered by uv for deterministic and lightning-fast builds.

Containerization: Fully Dockerized using a slim Python 3.11 image to ensure environment parity.

🐳 Getting Started
Build: docker build -t rideflow-env .

Run: docker run --rm rideflow-env

🏆 Benchmarking
The accuracy of this model was further validated against Kaggle benchmarks, achieving a Private Score of 0.53992 to confirm its stability and generalization on unseen data.# RideFlow-DynamicPricing-ML
