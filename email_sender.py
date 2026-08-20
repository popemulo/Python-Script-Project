import smtplib
from email.message import EmailMessage
from string import Template
from pathlib import Path


html = Template(Path('index.html').read_text())
email = EmailMessage()

recipients =['mulomba@aims.ac.za',
             "wilchoon@amazon.com",

             ]

email['from'] = 'Wilson Choongo'
email['to'] = ','.join(recipients)

email['subject'] = 'Welcome to Austin Texas!'

email.set_content(html.substitute(name="Popemulo"),'html')


with smtplib.SMTP(host='smtp.gmail.com',port=587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login('wilsonpopemulo@gmail.com','cvqu muny sudo jnac')
    smtp.send_message(email)
    print('All good boss!')

#cvqu muny sudo jnac