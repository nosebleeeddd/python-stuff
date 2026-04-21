import os
import subprocess
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

import docx
import datetime as dt

class InvoiceAutomation:

        # GUI, this root window will have many components
        def __init__(self):
            self.root = tk.Tk()
            self.root.title('Invoice Automation')
            self.root.geometry('500x600')

            # Create labels,entries,buttons for docx
            self.partner_label = tk.Label(self.root, text='Partner')
            self.partner_street_label = tk.Label(self.root, text='Partner Street')

            self.partner_zip_city_country_label = tk.Label(self.root, text='Partner ZIP Country')
            self.invoice_number_label = tk.Label(self.root, text='Invoice Number')
            self.service_description_label = tk.Label(self.root, text='Service Description')
            self.service_amount_label = tk.Label(self.root, text='Service Amount')
            self.service_single_price_label = tk.Label(self.root, text='Service Single Price')
            self.payment_method_label = tk.Label(self.root, text='Payment Method')

            self.payment_methods = {
                    'Main Bank': {
                        'Recipient': 'Anonymous',
                        'Bank': 'CapitalOne',
                        'IBAN': 'AB09 8721 4352 9823',
                        'BIC': 'ZYXWVUTS'
                    },
                    'Second Bank': {
                        'Recipient': 'Evil Company',
                        'Bank': 'Bye World Bank',
                        'IBAN': 'C321 8721 4352 9823',
                        'BIC': 'POASDPOS'
                    },
                    'Third bank': {
                        'Recipient': 'John Doe',
                        'Bank': 'Wells Fargot',
                        'IBAN': 'JL03 1236 4324 A423',
                        'BIC': 'IWNETHST'
                    }
            }


            # text entry boxes
            self.partner_entry = tk.Entry(self.root)
            self.partner_street_entry = tk.Entry(self.root)
            self.partner_zip_city_country_entry = tk.Entry(self.root)
            self.invoice_number_entry = tk.Entry(self.root)
            self.service_description_entry = tk.Entry(self.root)
            self.service_amount_entry = tk.Entry(self.root)
            self.service_single_price_entry = tk.Entry(self.root)

            self.payment_method = tk.StringVar(self.root)
            self.payment_method.set('Main Bank')


            # Bank dropdown menu
            self.payment_method_dropdown = tk.OptionMenu(self.root, self.payment_method, "Main Bank", "Second Bank", "Third Bank")
            # Button to create invoice
            self.create_button = tk.Button(self.root, text='Create Invoice', command=self.create_invoice)


            # Padding Options, Geometry manager for GUI layout
            padding_options = {'fill': 'x', 'expand': True, 'padx': 5, 'pady': 2}

            self.partner_label.pack(padding_options)
            self.partner_entry.pack(padding_options)
            self.partner_street_label.pack(padding_options)
            self.partner_street_entry.pack(padding_options)
            self.partner_zip_city_country_label.pack(padding_options)
            self.partner_zip_city_country_entry.pack(padding_options)
            self.invoice_number_label.pack(padding_options)
            self.invoice_number_entry.pack(padding_options)
            self.service_description_label.pack(padding_options)
            self.service_description_entry.pack(padding_options)
            self.service_amount_label.pack(padding_options)
            self.service_amount_entry.pack(padding_options)
            self.service_single_price_label.pack(padding_options)
            self.service_single_price_entry.pack(padding_options)
            self.payment_method_label.pack(padding_options)
            self.payment_method_dropdown.pack(padding_options)
            self.create_button.pack(padding_options)

            # event loop for Tkinter application
            self.root.mainloop()

        # Replace old text with new text from docx
        @staticmethod
        def replace_text(paragraph, old_text, new_text):
            if old_text in paragraph.text:
                paragraph.text = paragraph.text.replace(old_text, new_text)

        # create invoice using docx file as template
        def create_invoice(self):
            doc = docx.Document('template.docx')

            # .get method to return string value of selected option
            selected_payment_method = self.payment_methods[self.payment_method.get()]


            # Creating a template with replacement values
            try:
                replacements = {
                        "[Date]": dt.datetime.today().strftime('%Y-%m-%d'),
                        "[Partner]": self.partner_entry.get(),
                        "[Partner Street]": self.partner_street_entry.get(),
                        "[Partner ZIP_City_Country]": self.partner_zip_city_country_entry.get(),
                        "[Invoice Number]": self.invoice_number_entry.get(),
                        "[Service Description]": self.service_description_entry.get(),
                        "[Amount]": self.service_amount_entry.get(),
                        "[Single Price]": f"${float(self.service_single_price_entry.get()):.2f}",           #move '.' two spaces over for price
                        "[Full Price]": f'${float(self.service_amount_entry.get()) * float(self.service_single_price_entry.get()):.2f}',
                        "[Recipient]": selected_payment_method['Recipient'],
                        "[IBAN]": selected_payment_method['IBAN'],
                        "[BIC]": selected_payment_method['BIC'],

                }

            # error handling for input boxes
            except ValueError:
                messagebox.showerror('Error', 'Invalid amount or price!')
                return

            # REPLACE IN PARAGRAPHS OLD TEXT WITH REPLACEMENTS
            for paragraph in list(doc.paragraphs):
                for old_text, new_text in replacements.items():
                    self.replace_text(paragraph, old_text, new_text)

            # ACCESS AND REPLACE TEXT IN TABLES
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            for old_text, new_text in replacements.items():
                                self.replace_text(paragraph, old_text, new_text)

            # Save path defaults as .pdf
            save_path = filedialog.asksaveasfilename(defaultextension='.pdf', filetypes=[('PDF documents', '*.pdf')])
            # save filled out file as docx
            doc.save('filled.docx')

            # cmd to export as pdf, headless runs w/o GUI, then converts to pdf in dir
            subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', 'filled.docx', '--outdir', '.'], check=True)

            # user renames PDF, then moves to save path
            os.rename('filled.pdf', save_path)

            messagebox.showinfo('Success', 'Invoice created and saved successfully!')



if __name__ == '__main__':
    InvoiceAutomation()
