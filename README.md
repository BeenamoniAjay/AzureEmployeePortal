
# Azure Employee Management Portal

A Python Flask Employee Management Web Application hosted on Microsoft Azure App Service.

## Project Overview

This project demonstrates how to develop a web application, maintain its source code using GitHub, and deploy it to Microsoft Azure App Service.

The application provides basic employee management functionality through a web-based interface.

## Live Application

https://employee-portal-ajay.azurewebsites.net

## GitHub Repository

https://github.com/BeemanoniAjay/AzureEmployeePortal

## Technologies Used

- Python 3.13
- Flask
- SQLite
- HTML
- Microsoft Azure App Service
- GitHub
- GitHub Actions
- Azure Metrics

## Application Features

- Employee Dashboard
- View Employee Records
- Add New Employees
- Edit Employee Information
- Delete Employee Records
- Department Selection

## Architecture

User Browser
    |
    v
Microsoft Azure App Service
    |
    v
Python Flask Application
    |
    v
SQLite Database

Source Code and Deployment:

Developer → GitHub → GitHub Actions → Azure App Service

## Azure Deployment Details

| Configuration | Value |
|---|---|
| Cloud Platform | Microsoft Azure |
| Hosting Service | Azure App Service |
| Web App Name | employee-portal-ajay |
| Runtime | Python 3.13 |
| Pricing Tier | Free F1 |
| Deployment Source | GitHub |
| Deployment Workflow | GitHub Actions |

## Local Setup

1. Clone the repository:

   git clone https://github.com/BeemanoniAjay/AzureEmployeePortal.git

2. Open the project folder:

   cd AzureEmployeePortal

3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment on Windows:

   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Run the application:

   python app.py

7. Open the application in your browser:

   http://127.0.0.1:5000

## Deployment Workflow

1. Application source code is maintained in GitHub.
2. Azure App Service is connected to the GitHub repository.
3. GitHub Actions is used for the deployment workflow.
4. The application is hosted on Azure App Service.
5. Azure Metrics can be used to inspect supported application metrics.

## Testing

The following application operations were tested:

- Open the application
- View employee records
- Add an employee
- Edit employee details
- Delete an employee

## Cost Considerations

The application is hosted using the Azure App Service Free F1 tier.

The project is designed to avoid paid Azure resources. Other Azure services and add-ons may have separate charges.

## Limitations

- SQLite is currently used as the application database.
- Persistent database storage on Azure App Service requires further verification.
- Authentication and production-level security enhancements are future improvements.
- This project is a learning and portfolio demonstration, not a production-ready enterprise system.

## Future Enhancements

- Integrate a persistent cloud database.
- Implement secure user authentication.
- Improve application security.
- Expand Azure monitoring.
- Explore Azure networking and access control.

## Author

**Beemanoni Ajay**

GitHub: https://github.com/BeemanoniAjay


## Application Screenshots

### Dashboard
![Dashboard](screenshots/Screenshot%20%28550%29.png)

### Employee Management
![Employee Management](screenshots/Screenshot%20%28551%29.png)

### Add / Edit Employee
![Add Employee](screenshots/Screenshot%20%28552%29.png)

### Azure Hosted Application
![Azure Application](screenshots/Screenshot%20%28553%29.png)
