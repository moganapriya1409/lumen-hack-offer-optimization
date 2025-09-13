python -m venv .venv
.venv\Scripts\activate   # for Windows
pip install -r requirements.txt

# Run the simulation and generate offer results
python -m aiml.train_bandit_simulation

# Save the results
python -m aiml.save_offer_results

# Where the output is
outputs/offer_results.csv
