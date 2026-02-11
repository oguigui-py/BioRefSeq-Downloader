BioRefSeq-Downloader 🔬
🧬 What is it?

BioRefSeq-Downloader is a streamlined desktop application designed for the automated retrieval of genomic data. It allows researchers to search for specific species and batch download their RefSeq assemblies directly from the NCBI database through a modern, scientific, and intuitive interface.

🛠 Libraries Used

The project is built using Python and relies on the following key libraries:

🖥️ CustomTkinter: Provides the modern, dark-themed Graphical User Interface (GUI).

🧬 Biopython (Bio.Entrez): Enables communication with the NCBI API to fetch biological records.

📁 OS & Terminal: Manages file directories and executes system-level download commands via curl.

🚀 How to Run

To run the application on your machine, follow these setup steps:

📦 Set up the Environment: Open your terminal in the project folder and run: python3 -m venv .venv source .venv/bin/activate

📥 Install Dependencies: Execute the following command: pip install customtkinter biopython

🏁 Launch the App: Start the program by running: python3 main.py

📖 Step-by-Step Instructions

📧 Identify Yourself: Enter your email in the first field (required by NCBI to identify the source of requests).

🔍 Search Species: Type the scientific name of the species you are researching (e.g., Bacillus subtilis).

📂 Select Folder: Click the button to choose the destination folder where files will be saved on your Mac.

⚙️ Analyze: Click "Execute Analysis" to query the NCBI servers.

📥 Confirm Download: A pop-up window will appear showing how many files were found. Click "Download" to begin the process or "Cancel" to return.

💾 Check Results: Your files will be saved and automatically renamed following an organized pattern: Species_sp1.fna.gz, Species_sp2.fna.gz, etc.