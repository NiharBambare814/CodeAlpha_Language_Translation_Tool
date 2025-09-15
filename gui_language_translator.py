from tkinter.messagebox import showerror
from deep_translator import GoogleTranslator
import pyttsx3
import pyperclip
import ttkbootstrap as ttk
from ttkbootstrap.scrolled import ScrolledText
from ttkbootstrap.toast import ToastNotification

class LanguageTranslator:
    def __init__(self, master):
        self.master = master
        self.MainWindow()
        self.Widgets()
        self.engine = pyttsx3.init()

    def MainWindow(self):
        self.master.geometry('600x430+300+150')
        self.master.title('Language Translator')
        self.master.resizable(width=0, height=0)
        try:
            icon = ttk.PhotoImage(file='icon.png')
            self.master.iconphoto(False, icon)
        except Exception:
            pass

    def Widgets(self):
        self.canvas = ttk.Canvas(self.master, width=600, height=400)
        self.canvas.pack()
        try:
            self.logo = ttk.PhotoImage(file='logo.png').subsample(5, 5)
            self.canvas.create_image(75, 70, image=self.logo)
        except Exception:
            pass
        # Common languages for easier selection
        self.lang_dict = {
            'auto': 'Auto Detect',
            'en': 'English',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh-CN': 'Chinese (Simplified)',
            'ar': 'Arabic',
            'hi': 'Hindi',
            'bn': 'Bengali',
            'ur': 'Urdu',
            'tr': 'Turkish',
            'pl': 'Polish',
            'nl': 'Dutch',
            'sv': 'Swedish',
            'da': 'Danish',
            'no': 'Norwegian',
            'fi': 'Finnish',
            'he': 'Hebrew',
            'th': 'Thai',
            'vi': 'Vietnamese',
            'id': 'Indonesian',
            'ms': 'Malay',
            'tl': 'Filipino',
            'sw': 'Swahili',
            'af': 'Afrikaans',
            'zu': 'Zulu',
            'xh': 'Xhosa',
            'st': 'Sesotho',
            'tn': 'Setswana'
        }
        languages = list(self.lang_dict.values())
        self.from_language = ttk.Combobox(self.canvas, width=36, bootstyle='primary', values=languages)
        self.from_language.current(0)
        self.canvas.create_window(150, 140, window=self.from_language)
        try:
            self.arrow_icon = ttk.PhotoImage(file='arrows.png').subsample(15, 15)
            self.image_label = ttk.Label(self.master, image=self.arrow_icon)
            self.canvas.create_window(300, 140, window=self.image_label)
        except Exception:
            pass
        self.to_language = ttk.Combobox(self.canvas, width=36, bootstyle='primary', values=languages)
        self.to_language.current(21)
        self.canvas.create_window(450, 140, window=self.to_language)
        self.from_text = ScrolledText(self.master, font=("Dotum", 10), width=30, height=10)
        self.canvas.create_window(150, 250, window=self.from_text)
        self.to_text = ScrolledText(self.master, font=("Dotum", 10), width=30, height=10)
        self.canvas.create_window(450, 250, window=self.to_text)
        try:
            self.speaker_icon = ttk.PhotoImage(file='speaker.png').subsample(5, 4)
        except Exception:
            self.speaker_icon = None
        try:
            self.copy_icon = ttk.PhotoImage(file='copy.png').subsample(5, 4)
        except Exception:
            self.copy_icon = None
        self.speak_button = ttk.Button(self.master, image=self.speaker_icon, bootstyle='secondary', state=ttk.DISABLED, command=self.speak)
        self.canvas.create_window(355, 355, window=self.speak_button)
        self.copy_button = ttk.Button(self.master, image=self.copy_icon, bootstyle='secondary', state=ttk.DISABLED, command=self.copy_to_clipboard)
        self.canvas.create_window(395, 355, window=self.copy_button)
        self.translate_button = ttk.Button(self.master, text='Translate', width=20, bootstyle='primary', command=self.translate)
        self.canvas.create_window(300, 400, window=self.translate_button)

    def translate(self):
        try:
            src_lang = self.from_language.get()
            dest_lang = self.to_language.get()
            text = self.from_text.get(1.0, ttk.END).strip()
            if not text:
                showerror(title='Invalid Input', message='Please enter text to translate!')
                return
            src_code = [k for k, v in self.lang_dict.items() if v == src_lang]
            dest_code = [k for k, v in self.lang_dict.items() if v == dest_lang]
            if not src_code:
                src = 'auto'
            else:
                src = src_code[0]
            if not dest_code:
                dest = 'en'
            else:
                dest = dest_code[0]
            translator = GoogleTranslator(source=src, target=dest)
            translation = translator.translate(text)
            self.to_text.delete(1.0, ttk.END)
            self.to_text.insert(ttk.END, translation)
            self.speak_button.configure(state=ttk.ACTIVE)
            self.copy_button.configure(state=ttk.ACTIVE)
        except TypeError:
            showerror(title='Invalid Input', message='Make sure you have entered valid input!')
        except Exception as e:
            showerror(title='Translation Error', message=f'Error: {str(e)}. Make sure you have internet connection!')

    def speak(self):
        text = self.to_text.get(1.0, ttk.END)
        self.engine.setProperty('rate', 125)
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[1].id)
        self.engine.say(text)
        self.engine.runAndWait()

    def copy_to_clipboard(self):
        toast = ToastNotification(
            title='Clip Board',
            message='Text has been copied to clipboard!',
            duration=3000,
        )
        toast.show_toast()
        text = self.to_text.get(1.0, ttk.END)
        pyperclip.copy(text)

if __name__ == "__main__":
    root = ttk.Window(themename="cosmo")
    application = LanguageTranslator(root)
    root.mainloop()
