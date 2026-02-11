# import streamlit as st
# import nltk
# from nltk.tokenize import word_tokenize, sent_tokenize
# from langdetect import detect
# from transformers import MarianMTModel, MarianTokenizer
# import time

# # Download NLTK resources
# nltk.download('punkt')

# # Load MarianMT model and tokenizer
# model_name = "Helsinki-NLP/opus-mt-fr-en"  # French to English translation
# tokenizer = MarianTokenizer.from_pretrained(model_name)
# model = MarianMTModel.from_pretrained(model_name)

# # Title for Streamlit app
# st.title("Text Translation and Analysis")
# st.text("Break Down Language Barriers: Translate Your World with Ease")


# # Sidebar for file upload
# st.sidebar.title("Upload File")
# uploaded_file = st.sidebar.file_uploader("Choose a text file", type=["txt"])

# if uploaded_file is not None:
#     # Open the file in read mode with utf-8 encoding
#     Ftext = uploaded_file.read().decode("utf-8")

#     with st.spinner("Analysing the input file"):
#         time.sleep(10)

#     # Display the content of the file
#     st.subheader("Given Input Text")
#     st.text(Ftext)

#     with st.spinner("Converting into word tokenize"):
#         time.sleep(5)

#     # Tokenize into words
#     words = word_tokenize(Ftext)
#     st.subheader("Tokenized Words")
#     st.write(words)

#     with st.spinner("Converting into sentence tokenize"):
#         time.sleep(5)

#     # Tokenize into sentences
#     sentences = sent_tokenize(Ftext)
#     st.subheader("Tokenized Sentences")
#     st.write(sentences)

#     with st.spinner("Detecting language "):
#         time.sleep(5)

#     # Detect language
#     detect_lang = detect(Ftext)
#     st.subheader("Detected Language")
#     st.write(detect_lang)

#     with st.spinner("Calculating Number of Lines"):
#         time.sleep(3)

#     # Statistical analysis
#     no_lines = Ftext.count('\n') + 1
#     st.subheader("Number of Lines")
#     st.write(no_lines)

#     with st.spinner("Calculating Number of words"):
#         time.sleep(3)

#     count_words = Ftext.split()
#     num_words = len(count_words)
#     st.subheader("Number of Words")
#     st.write(num_words)

#     with st.spinner("Calculating Number of characters"):
#         time.sleep(3)

#     num_char = sum(len(word) for word in count_words)
#     st.subheader("Number of Characters")
#     st.write(num_char)

#     with st.spinner("Translating...."):
#         time.sleep(180)

#     # Translate the text
#     translated_sentences = []
#     for sentence in sentences:
#         translated_sentence = model.generate(**tokenizer(sentence, return_tensors="pt", padding=True, truncation=True, max_length=512))
#         translated_sentences.append(tokenizer.decode(translated_sentence[0], skip_special_tokens=True))

#     # Display translated text
#     st.subheader("Translated Text")
#     st.write("\n".join(translated_sentences))

   













import streamlit as st
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from langdetect import detect
from transformers import MarianMTModel, MarianTokenizer
import time

# Download NLTK resources
nltk.download('punkt')

# Load translation models and tokenizers
fr_en_model_name = "Helsinki-NLP/opus-mt-fr-en"
en_fr_model_name = "Helsinki-NLP/opus-mt-en-fr"

fr_en_tokenizer = MarianTokenizer.from_pretrained(fr_en_model_name)
fr_en_model = MarianMTModel.from_pretrained(fr_en_model_name)

en_fr_tokenizer = MarianTokenizer.from_pretrained(en_fr_model_name)
en_fr_model = MarianMTModel.from_pretrained(en_fr_model_name)

# Title for Streamlit app
st.title("Text Translation and Analysis")
st.text("Break Down Language Barriers: Translate Your Word with Ease")

# Sidebar for file upload
st.sidebar.title("Upload File")
uploaded_file = st.sidebar.file_uploader("Choose a text file", type=["txt"])

if uploaded_file is not None:
    # Read file
    Ftext = uploaded_file.read().decode("utf-8")

    with st.spinner("Analysing the input file"):
        time.sleep(3)

    # Display input text
    st.subheader("Given Input Text")
    st.text(Ftext)

    # Word tokenization
    with st.spinner("Converting into word tokenize"):
        time.sleep(2)

    words = word_tokenize(Ftext)
    st.subheader("Tokenized Words")
    st.write(words)

    # Sentence tokenization
    with st.spinner("Converting into sentence tokenize"):
        time.sleep(2)

    sentences = sent_tokenize(Ftext)
    st.subheader("Tokenized Sentences")
    st.write(sentences)

    # Language detection
    with st.spinner("Detecting language"):
        time.sleep(2)

    detect_lang = detect(Ftext)
    st.subheader("Detected Language")
    st.write(detect_lang)

    # Text statistics
    no_lines = Ftext.count('\n') + 1
    st.subheader("Number of Lines")
    st.write(no_lines)

    num_words = len(Ftext.split())
    st.subheader("Number of Words")
    st.write(num_words)

    num_char = sum(len(word) for word in Ftext.split())
    st.subheader("Number of Characters")
    st.write(num_char)

    # Translation
    with st.spinner("Translating..."):
        time.sleep(3)

    translated_sentences = []

    # French → English
    if detect_lang == "fr":
        for sentence in sentences:
            inputs = fr_en_tokenizer(sentence, return_tensors="pt", padding=True, truncation=True, max_length=512)
            outputs = fr_en_model.generate(**inputs)
            translated_sentences.append(
                fr_en_tokenizer.decode(outputs[0], skip_special_tokens=True)
            )
        target_language = "English"

    # English → French
    elif detect_lang == "en":
        for sentence in sentences:
            inputs = en_fr_tokenizer(sentence, return_tensors="pt", padding=True, truncation=True, max_length=512)
            outputs = en_fr_model.generate(**inputs)
            translated_sentences.append(
                en_fr_tokenizer.decode(outputs[0], skip_special_tokens=True)
            )
        target_language = "French"

    else:
        st.error("Detected language is not supported. Only English and French are supported.")
        translated_sentences = []
        target_language = ""

    # Display translated text
    if translated_sentences:
        st.subheader(f"Translated Text ({target_language})")
        st.write("\n".join(translated_sentences))
