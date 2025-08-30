
def create_echo_verse_audiobook(pdf_path, output_dir):
    # Step 1: Extract text from PDF
    pdf_text = ""
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text = page.extract_text()
            if text:  # Avoid None values
                pdf_text += text + "\n"

    if not pdf_text.strip():
        print("No text could be extracted from the PDF.")
        return

    # Step 2: Save audio file
    audio_output_path = os.path.join(output_dir, "EchoVerse_Audiobook.mp3")

    with client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",  # or "tts-1-hd"
        voice="verse",
        input=pdf_text
    ) as response:
        response.stream_to_file(audio_output_path)

    print(f"Audiobook created successfully at: {audio_output_path}")

# --- GUI implementation ---
def main_gui():
    def select_file_and_create():
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file_path:
            output_folder = "audiobooks"
            os.makedirs(output_folder, exist_ok=True)
            create_echo_verse_audiobook(file_path, output_folder)

    root = tk.Tk()
    root.title("EchoVerse Audiobook Creator")

    label = tk.Label(root, text="Select a PDF to convert to an audiobook.")
    label.pack(pady=10)

    convert_button = tk.Button(root, text="Convert PDF to Audiobook", command=select_file_and_create)
    convert_button.pack(pady=10)

    root.mainloop()

if _name_ == "_main_":
    main_gui()
