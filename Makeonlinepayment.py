import qrcode
#taking upi id as a input
upi_id = input("Enter your upi ID: ")
#defining the payment url based on the upi id and the payment app
# you can modify these url based on the payment app you want to support
phonepe_url = f'upi://pay?pa={upi_id}&pn=Recepient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recepient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recepient%20Name&mc=1234'

#create qr codes for each payment app
phonepe_qr = qrcode.make(phonepe_url)
google_pay_qr = qrcode.make(google_pay_url)
paytm_qr = qrcode.make(paytm_url)

#save the qr code to image file
phonepe_qr.save('phonepe_qr.png')
google_pay_qr.save('google_pay_qr.png')
paytm_qr.save('paytm_qr.png')

#display the qr code (pillow library)
phonepe_qr.show()
google_pay_qr.show()
paytm_qr.show()