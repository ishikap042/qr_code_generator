import qrcode

upi_id = input("enter upi id : ")

#upi : //pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

phonepe_url = f'upi://pa?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url = f'upi://pa?pa={upi_id}&pn=Recipient%20Name&mc=1234'
goggle_pay_url = f'upi://pa?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#create qr code for each payment app

phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
goggle_pay_qr = qrcode.make(goggle_pay_url)

#save the qr code to img file

phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
goggle_pay_qr.save('goggle_pay_qr.png')

#display the qr code

phonepe_qr.show()
paytm_qr.show()
goggle_pay_qr.show()