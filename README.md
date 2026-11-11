# Azure DevOps Python Translator

A Python English-to-Spanish translation project automated with Azure DevOps Pipelines.

## Project Overview

This project uses Microsoft Translator to translate the phrase **“Hello, how are you?”** from English into Spanish.

Azure DevOps automates the process by downloading the source code, setting up Python, and running the translation script. The original phrase and translated text appear in the pipeline logs.

## How the Pipeline Works

1. **Check out the repository:** Download the project files to the pipeline agent.
2. **Set up Python:** Make Python 3 available on an Ubuntu agent.
3. **Provide the API key:** Pass the translation key to the script through the `TRANSLATOR_KEY` environment variable.
4. **Run the translator:** Execute `python app.py`.
5. **View the output:** Display the English phrase and Spanish translation in the logs.
6. **Clean up:** Perform automatic post-job repository checkout cleanup.

The YAML configuration triggers the pipeline when changes are pushed to the `main` branch of its connected repository. It runs the Python script directly; it does not package or deploy an application.

## Repository Files

| File | Purpose |
|------|---------|
| `app.py` | Sends a request to Microsoft Translator and prints the translation. |
| `azure-pipelines-1.yml` | Defines the Azure DevOps pipeline. |
| `Azure DevOps translator pipeline flowchart-1 (2).png` | Illustrates the pipeline workflow. |
| `Pipelines - Run 20260926.16.pdf` | Documents a successful pipeline run. |
| `README.md` | Explains the project and setup. |

## Pipeline Diagram

![Azure DevOps Python Translator Pipeline](<Azure DevOps translator pipeline flowchart-1 (2).png>)

## Requirements

- Python 3
- An Azure Translator resource with a valid API key
- An Azure DevOps project to run the automated pipeline

The script uses Python’s standard library, so no additional Python packages are required.

## Azure DevOps Setup

1. Connect the source repository to an Azure DevOps pipeline.
2. Select `azure-pipelines-1.yml` as the pipeline configuration.
3. Add the API key as the secret pipeline variable referenced in the YAML file.
4. Confirm that the variable is mapped to `TRANSLATOR_KEY` in the script step.
5. Run the pipeline.
6. Open **Translate a test phrase** to review the output.

Uploading this project to GitHub does not automatically connect it to Azure DevOps. The pipeline must be configured to use the repository.

## Run Locally

Set the `TRANSLATOR_KEY` environment variable to your Azure Translator API key, then run:

    python app.py

The script prints the original English phrase and its Spanish translation.

A valid Translator key compatible with the API endpoint used in `app.py` is required.

## Credential Security

The script reads its API key from an environment variable rather than storing it in the source code.

Keep the actual API key in a secret variable in Azure DevOps. Never commit API keys, passwords, or other credentials to this repository.

## Successful Pipeline Run

Azure DevOps run **20260926.16** completed successfully, as shown by the green success status in the saved run summary.

[View the successful pipeline run summary](<Pipelines - Run 20260926.16.pdf>)

The PDF documents the run status. To view the translation output, open the run in Azure DevOps and select **Translate a test phrase**.

## Skills Demonstrated

- Python scripting
- REST API integration
- JSON request and response handling
- Azure DevOps YAML pipelines
- Automated script execution
- Environment-based credential handling
- Pipeline log and result review
