# test input 

- flight number ly001 and date 11/16/25 . departure, currency USD , no.of adults : 5 , no.of lugage : 3. 

and then 

- 2,flight class economy and preferred time is 10 am and msg for steward be on the time and email hamza123@gmail.com

# its logs in Logs/vip_invoice.log

# sample output 
🤖 Bot: <h2><b>BOOKING INVOICE - UpgradeVIP Services</b></h2>
<br>
<b>Flight Information:</b>
- Flight: ly001 on 11/16/25
- Departure:
  TLV
  00:45
  Ben Gurion Airport TLV

<br><b> Service Type:</b> EasyFlow

<br><b>Service Details:</b>
- Adults: 5.0
- Luggage: 3.0 pieces
- Meeting Time: 10 am
- Special Instructions: be on the time

<br><b>Payment Summary:</b>
- Service Price: $270.0 USD
- Total Amount: $270.0 USD

<br><b>Contact Information:</b>
- Email: hamza123@gmail.com

<br><b>Description:</b>
- Meeting point: Ground floor entrance 1 terminal 3,Fast track: Yes,Service details: Fast track security check and passport control,Upto 4pcs luggage assistance,Luggage assistance: Yes,Lounge Access: If passenger has access,Farewell: Passport control

<br><b>Important Notes:</b>
- Service refund policy: Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight
- Please arrive 15 minutes before scheduled meeting time
You:




# features 
in invoice it just need all those fields which are present in invoice .
i.e 
<b>Flight Information:</b>
- Flight: ly001 on 11/16/25
- Departure:
  TLV
  00:45
  Ben Gurion Airport TLV

  this will come from flight details whic user enters
i.e   <br><b> Service Type:</b> EasyFlow

<br><b>Service Details:</b>
- Adults: 5.0
- Luggage: 3.0 pieces
- Meeting Time: 10 am
- Special Instructions: be on the time

here the user selects the card by number or name which is 2 in this case(EasyFlow)
after presenting him vip services cards 

other info like no,of adults etc taken by user and showed in invoice


i.e
<br><b>Payment Summary:</b>
- Service Price: $270.0 USD
- Total Amount: $270.0 USD

the card or service he selected its price been extracted here.


i.e
<br><b>Contact Information:</b>
- Email: hamza123@gmail.com
   taken from user.

i.e <br><b>Description:</b>
- Meeting point: Ground floor entrance 1 terminal 3,Fast track: Yes,Service details: Fast track security check and passport control,Upto 4pcs luggage assistance,Luggage assistance: Yes,Lounge Access: If passenger has access,Farewell: Passport control

<br><b>Important Notes:</b>
- Service refund policy: Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight
- Please arrive 15 minutes before scheduled meeting time




the refund_text and words are extracted from that exact card which user selected.




