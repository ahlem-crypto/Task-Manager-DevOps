\# Task Manager – DevOps Project



\## 1. Project Description



Task Manager is a Python application developed as part of a DevOps project. It allows users to manage their tasks through basic operations such as adding, updating, completing, deleting, and searching for tasks.



The project also uses automated testing and GitHub Actions to ensure code quality and reliable integration.



\## 2. Project Features



The application provides the following features:



\- Add new tasks.

\- Manage task lists.

\- Update existing tasks.

\- Mark tasks as completed.

\- Delete tasks.

\- Search for tasks.

\- Store and retrieve task data.



\## 3. Technologies Used



\- Python 3.12

\- Git and GitHub

\- GitHub Actions

\- Pytest

\- Flake8



\## 4. Project Structure



```text

Task-Manager-DevOps/

│

├── main.py

├── requirements.txt

├── README.md

│

├── task\_manager/

│   ├── add\_list.py

│   ├── delete\_search.py

│   ├── storage.py

│   └── update\_complete.py

│

├── tests/

│   ├── test\_add\_list.py

│   ├── test\_delete\_search.py

│   ├── test\_storage.py

│   └── test\_update\_complete.py

│

└── .github/

&#x20;   └── workflows/

&#x20;       ├── ci.yml

&#x20;       └── cd.yml

```



\## 5. Installation



\### Requirements



\- Python 3.12 or later

\- Git

\- pip



\### Clone the Repository



```bash

git clone https://github.com/ahlem-crypto/Task-Manager-DevOps.git

```



Navigate to the project directory:



```bash

cd Task-Manager-DevOps

```



\### Install Dependencies



```bash

python -m pip install -r requirements.txt

```



\## 6. Run the Application



To start the application, execute:



```bash

python main.py

```



\## 7. Run Unit Tests



The project uses Pytest to execute unit tests.



Run all tests:



```bash

python -m pytest -v

```



The tests cover the main application features, including:



\- Adding and managing tasks.

\- Updating and completing tasks.

\- Deleting and searching for tasks.

\- Storing and retrieving task data.



\## 8. Code Quality



Flake8 is used to check Python code quality and formatting.



Run the code quality check:



```bash

python -m flake8 main.py task\_manager tests

```



\## 9. Continuous Integration (CI)



The project uses GitHub Actions for Continuous Integration.



The CI workflow is defined in:



`.github/workflows/ci.yml`



It runs automatically when:



\- Code is pushed to the main branch.

\- A Pull Request targets the main branch.



The pipeline includes the following steps:



1\. Checkout the repository.

2\. Set up Python 3.12.

3\. Install project dependencies.

4\. Check code quality using Flake8.

5\. Run unit tests using Pytest.



The pipeline helps detect errors before changes are integrated into the main branch.



\## 10. Continuous Delivery (CD)



The project includes a GitHub Actions workflow for Continuous Delivery.



The CD workflow is defined in:



`.github/workflows/cd.yml`



It performs the following operations:



1\. Checkout the repository.

2\. Create a ZIP package containing the project files.

3\. Upload the ZIP package as a GitHub Actions artifact.



The workflow can be triggered manually from the GitHub Actions tab or automatically when code is pushed to the main branch.



The generated artifact is named:



`task-manager-package`



\## 11. Team Members and Responsibilities



| GitHub Username | Responsibilities |

|---|---|

| ahlem-crypto (احلام العبيد)| Project Manager, repository management, CI/CD configuration, project integration and testing. |

| fatimohamade7777777-tech (بلخيرة ايمان) | Implementation of task list and add-task features, with unit tests. |

| bounouaroujdane-alt(بونوار وجدان) | Implementation of update and complete task features, with unit tests. |

| larbiaouinatdz-svg (عوينات خديجة)| Implementation of delete and search task features, with unit tests. |



\## 12. Repository



GitHub Repository:



https://github.com/ahlem-crypto/Task-Manager-DevOps



\## 13. Conclusion



This project demonstrates the use of Git, GitHub, feature branches, Pull Requests, code reviews, automated testing, Continuous Integration, and Continuous Delivery in a collaborative software development environment.

