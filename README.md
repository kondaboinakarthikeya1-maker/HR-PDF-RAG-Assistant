# HR PDF RAG Assistant

An AI-powered HR document assistant that allows users to upload HR PDF documents and ask questions about their content. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-based answers using Google Gemini.

## Features

- Upload HR PDF documents through a Streamlit interface.
- Extract text from PDF pages using PyMuPDF.
- Split extracted text into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store document chunks and embeddings in ChromaDB.
- Retrieve the three most relevant chunks for a user's question.
- Generate answers using Google Gemini.
- Display source document names and page numbers.
- Maintain chat history during the session.
- Restrict answers to the uploaded document context.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| Google Gemini | AI-generated responses |

## How It Works

1. **PDF Upload:** The user uploads an HR PDF document.
2. **Text Extraction:** Text is extracted from each PDF page.
3. **Text Chunking:** Extracted text is split into smaller chunks.
4. **Embedding Generation:** Sentence Transformers converts chunks into vector embeddings.
5. **Vector Storage:** ChromaDB stores the text chunks, embeddings, and page metadata.
6. **Question Processing:** The user's question is converted into an embedding.
7. **Retrieval:** ChromaDB retrieves the three most relevant document chunks.
8. **Answer Generation:** Google Gemini generates an answer using the retrieved context.
9. **Source Display:** The application displays the source document and relevant page numbers.

## Project Structure

```text
HR-PDF-RAG-Assistant/
│
├── app.py
├── app_hist.py
├── test.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kondaboinakarthikeya1-maker/HR-PDF-RAG-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd HR-PDF-RAG-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Get an API key from Google AI Studio:

https://aistudio.google.com/apikey

Set the key in your PowerShell session:

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

Do not upload your API key or `.env` file to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Usage

1. Start the application.
2. Upload an HR PDF document using the sidebar.
3. Click **Process PDF**.
4. Wait for the document processing to complete.
5. Enter your question in the chat box.
6. Read the generated answer and its source page references.


## Application Screenshot

![HR PDF RAG Assistant](screenshots/hr-pdf-assistant.jpeg)

## Important Notes

- The application is designed to answer questions using the uploaded document context.
- If the retrieved document context does not contain the requested information, the application instructs Gemini to say that the uploaded HR document does not provide the information.
- Processing another PDF replaces the existing ChromaDB collection used by this application.
- Keep API credentials private.

## Author

**Kondaboina Venkata Karthikeya**

- GitHub: https://github.com/kondaboinakarthikeya1-maker
- Project: [HR PDF RAG Assistant](https://github.com/kondaboinakarthikeya1-maker/HR-PDF-RAG-Assistant)
