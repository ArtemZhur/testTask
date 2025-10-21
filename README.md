Python 3.8 or higher
pip (Python package manager)
Virtualenv (recommended for isolated environments)

Setting Up the Environment Locally

Clone the RepositoryClone this repository to your local machine:
git clone <repository-url>
cd api-html-validator


Create a Virtual EnvironmentSet up a virtual environment to manage dependencies:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


Install DependenciesInstall the required Python packages:
pip install -r requirements.txt 


Running the Tests

Ensure Virtual Environment is ActiveActivate the virtual environment if not already active:
source venv/bin/activate  # On Windows: venv\Scripts\activate


To run containers: 
docker compose up -d 

Run TestsExecute the test suite using pytest:
pytest tests/ -v -s  --alluredir=allure-results


Troubleshooting

ModuleNotFoundError: Ensure the virtual environment is active and dependencies are installed.
Network Errors: Verify the API URL is accessible and your internet connection is stable.
Test Failures: Check the test logs in the terminal or enable verbose mode with pytest -v.

For further assistance, please open an issue in the repository.