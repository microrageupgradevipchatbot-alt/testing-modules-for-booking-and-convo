### transfer.py

#### How to run:
1. Open your virtual environment in the terminal (if not already activated):
   ```
   .\.venv\Scripts\Activate
   ```
2. Press the play button in Visual Studio Code or run the script using:
   ```
   python transfer.py
   ```

---

#### What it does:
- Calls the flight details endpoint and formats the JSON response for the user.
- Asks the user to choose arrival or departure, preferred currency, and number of adults.
- Calls the transport services endpoint based on the user's choices.
- Formats and displays available transport service cards to the user.

##### Additional Features:
1. **Currency symbol:**  
   Shows the correct currency symbol according to the user's preferred currency (USD, EUR, GBP).
2. only takes relevant field from api endpoint not whole json
---

#### Test Input:
```
flight number ly001 and date 11/16/25, departure, currency USD, no.of adults: 4
```

---

#### Sample Output:

You:  flight number ly001 and date 11/16/25 and departure and preffered currency is USD and no.of adults:4

2025-11-17 11:44:15 INFO Upgrade-Vip: 📥 Messages sending to llm: [{'role': 'user', 'content': 'flight number ly001 and date 11/16/25 and departure and preffered currency is USD and no.of adults:4'}]

2025-11-17 11:44:17 INFO Upgrade-Vip: 🛫 Calling flight details API with parameters:
2025-11-17 11:44:17 INFO Upgrade-Vip:    - Flight Number: LY001
2025-11-17 11:44:17 INFO Upgrade-Vip:    - Flight Date: 11/16/2025
2025-11-17 11:44:17 INFO Upgrade-Vip: 🌐 Calling Production endpoint: https://order.dev.upgradevip.com/api/v1/get_flight_details?flight_number=LY001&flightdate=11/16/2025

2025-11-17 11:44:19 INFO Upgrade-Vip: ✅ Successfully connected to flight details API (Production) : {'code': 1, 'messag
e': 'success', 'data': [{'flight_no': 'LY001', 'is_both': 2, 'airline': 'El Al Israel Airlines', 'airline_id': '503', 'origin': 'LLBG', 'origin_time': '00:45', 'destination': 'KJFK', 'origin_iata_code': 'TLV', 'destination_iata_code': 'JFK', 'org_hr': '00', 'org_mn': '45', 'des_hr': '05', 'des_mn': '45', 'date_arrival': '16 Nov 2025', 'time_arrival': '05:45', 'date_departure': '16 Nov 2025', 'destination_time': '05:45', 'destinationName': 'John F. Kennedy International Airport ', 'originName': 'Ben Gurion Airport TLV', 'travel_type': 'arrival', 'airport': '167', 'origin_airport_name': 'Ben Gurion Airport TLV', 'origin_airport_lat': '32.006833306', 'origin_airport_long': '34.885329792', 'origin_airport': '4', 'destination_airport_name': 'John F. Kennedy International Airport JFK', 'destination_airport_lat': '40.6399278', 'destination_airport_long': '-73.7786925', 'destination_airport': '167', 'status': 1}]}

2025-11-17 11:44:26 INFO Upgrade-Vip: 🚪 Inside Formatting flight choice message function

2025-11-17 11:44:26 INFO Upgrade-Vip: ✈️ Formatted flight choice message: Departure:
TLV   00:45
16 Nov 2025
Ben Gurion Airport TLV

Arrival:
JFK   05:45
16 Nov 2025
John F. Kennedy International Airport

Which do you want to choose: arrival or departure?


2025-11-17 11:44:31 INFO Upgrade-Vip: 🚗 Calling Transport services API - airport_id=4, currency=USD

2025-11-17 11:44:31 INFO Upgrade-Vip: 🌐 Calling Production endpoint: https://order.dev.upgradevip.com/api/v1/get_vehicles?is_arrival=1&airport_id=4&currency=USD

2025-11-17 11:44:32 INFO Upgrade-Vip: ✅ Successfully connected to transport services API (Production:{'code': 1, 'messa
ge': 'success', 'data': [{'id': '4', 'airport_id': '4', 'name': 'Mercedes S Class (3 pax, 2-3 luggage), or similar - First Class', 'supplier_id': '286', 'vehicle_id': '52', 'price': 13, 'ten': '25.00', 'thirty': '0', 'plus': '5.92', 'currency': 'USD', 'is_arrival': '0', 'is_active': '1', 'is_approved': '1', 'last_edit_price': '1744219527', 'words': 'Ultra Luxurious,Exclusive,Intelligent,Per additional stop in the city 65 USD (invoiced separately),30 minutes waiting time included,For Arrival and Departure pickups - 77 USD waiting time per hour or part thereof after 30 minutes', 'capacity': '3', 'photo': 'https://manage.upgradevip.com/uploads/vehicles/156864323730.jpg', 'airport_name': 'Ben Gurion Airport TLV', 'title': '', 'v_id': '52', 'price_mutiple': '1.29', 'supplier_multiplier': None, 'org_price': '10.00'}, {'id': '5', 'airport_id': '4', 'name': 'Mercedes V Class (6 pax, 6-8 luggage), or similar - Business Class', 'supplier_id': '286', 'vehicle_id': '53', 'price': 7, 'ten': '25.00', 'thirty': '0', 'plus': '4.00', 'currency': 'USD', 'is_arrival': '0', 
'is_active': '1', 'is_approved': '1', 'last_edit_price': '1744213216', 'words': 'Business Comfort,Spacious,Smart,Per additional stop in the city 65 USD (invoiced separately),30 minutes waiting time included,For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes', 'capacity': '6', 'photo': 'https://manage.upgradevip.com/uploads/vehicles/156864312155.jpg', 'airport_name': 'Ben Gurion Airport TLV', 'title': '', 'v_id': '53', 'price_mutiple': '1.29', 'supplier_multiplier': None, 'org_price': '5.60'}, {'id': '3', 'airport_id': '4', 'name': 'Mercedes Sprinter (19 pax, 1 luggage pp), or similar - Business Class', 'supplier_id': '286', 'vehicle_id': '60', 'price': 11, 'ten': '26.00', 'thirty': '0', 'plus': '3.60', 'currency': 'USD', 'is_arrival': '0', 'is_active': '1', 'is_approved': '1', 'last_edit_price': '1744209017', 'words': 'Ideal for Groups,Comfortable,Extra luggage,Per additional stop in the city 65 USD (invoiced separately),30 minutes waiting time included,For Arrival and Departure pickups - 65 USD waiting time 
per hour or part thereof after 30 minutes', 'capacity': '19', 'photo': 'https://manage.upgradevip.com/uploads/vehicles/166288461728.png', 'airport_name': 'Ben Gurion Airport TLV', 'title': '', 'v_id': '60', 'price_mutiple': '1.29', 'supplier_multiplier': None, 'org_price': '8.90'}, {'id': '24', 'airport_id': '4', 'name': 'Mercedes Sprinter (15 pax, 1 luggage pp) or similar - VIP Class', 'supplier_id': '286', 'vehicle_id': '75', 'price': 17, 'ten': '26.00', 'thirty': '0', 
'plus': '2.00', 'currency': 'USD', 'is_arrival': '0', 'is_active': '1', 'is_approved': '1', 'last_edit_price': '1662886833', 'words': 'Ideal for Groups,Big Seats,Luxury,Per additional stop in the city 65 USD (invoiced separately),30 minutes waiting time included,For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes', 'capacity': '15', 'photo': 'https://manage.upgradevip.com/uploads/vehicles/166288572473.png', 'airport_name': 'Ben Gurion Airport TLV', 'title': '', 'v_id': '75', 'price_mutiple': '1.29', 'supplier_multiplier': None, 'org_price': '13.50'}, {'id': '257', 'airport_id': '4', 'name': 'Luxury SUV Chevrolet Suburban 2023 (4 pax, 1 luggage pp), or similar 
- Business Class', 'supplier_id': '286', 'vehicle_id': '332', 'price': 8, 'ten': '25.00', 'thirty': '0', 'plus': '5.20', 'currency': 'USD', 'is_arrival': '0', 'is_active': '1', 'is_approved': '1', 'last_edit_price': '1744226702', 'words': 'Ultra Luxurious,Spacious,Executive Look,Per additional stop in the city 65 USD (invoiced separately),30 minutes waiting time included,For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes', 'capacity': '6', 'photo': 'https://manage.upgradevip.com/uploads/vehicles/16756301639.jpg', 'airport_name': 'Ben Gurion Airport TLV', 'title': '', 'v_id': '332', 'price_mutiple': '1.29', 'supplier_multiplier': None, 'org_price': '6.00'}, {'id': '261', 'airport_id': '4', 'name': 'Mercedes V Class with Armed Driver - Business Class', 'supplier_id': '2395', 'vehicle_id': '336', 'price': 22, 'ten': '30.00', 'thirty': '0', 'plus': '15.00', 'currency': 'USD', 'is_arrival': '0', 'is_active': '1', 'is_approved': '1', 'last_edit_price': '1696777357', 'words': 'Opulent, Secure, Chauffeured', 'capacity': '6', 'photo': 'https://manage.upgradevip.com/uploads/vehicles/default.png', 'airport_name': 'Ben Gurion Airport TLV', 'title': '', 'v_id': '336', 'price_mutiple': '1.29', 'supplier_multiplier': None, 'org_price': '16.70'}]})

2025-11-17 11:44:32 INFO Upgrade-Vip: 🚪 Inside Formatting transport services message function

2025-11-17 11:44:32 INFO Upgrade-Vip: 🚗 Formatted transport services message: Available Transport Services:

1. **Title:** Mercedes S Class (3 pax, 2-3 luggage), or similar - First Class
   **Price:** $13
**Description:**
Ultra Luxurious
Exclusive
Intelligent
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 77 USD waiting time per hour or part thereof after 30 minutes

==================================================

2. **Title:** Mercedes V Class (6 pax, 6-8 luggage), or similar - Business Class
   **Price:** $7
**Description:**
Business Comfort
Spacious
Smart
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

3. **Title:** Mercedes Sprinter (19 pax, 1 luggage pp), or similar - Business Class
   **Price:** $11
**Description:**
Ideal for Groups
Comfortable
Extra luggage
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

4. **Title:** Mercedes Sprinter (15 pax, 1 luggage pp) or similar - VIP Class
   **Price:** $17
**Description:**
Ideal for Groups
Big Seats
Luxury
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

5. **Title:** Luxury SUV Chevrolet Suburban 2023 (4 pax, 1 luggage pp), or similar - Business Class
   **Price:** $8
**Description:**
Ultra Luxurious
Spacious
Executive Look
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

6. **Title:** Mercedes V Class with Armed Driver - Business Class
   **Price:** $22
**Description:**
Opulent
Secure
Chauffeured

==================================================

Please select a transport service by typing the number (e.g., '1', '2', etc.)



2025-11-17 11:44:36 INFO Upgrade-Vip: 🔄 Agent response: {'messages': [HumanMessage(content='flight number ly001 and date 11/16/25 and departure and preffered currency is USD and no.of adults:4', additional_kwargs={}, response_metadata={}, id='73237c03-8a18-4c99-a27c-88b3a4460aca'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'flight_details_tool', 'arguments': '{"flight_number": "LY001", "flight_date": "11/16/2025"}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--139393df-45af-4bff-a83b-b29ac93bd075-0', tool_calls=[{'name': 'flight_details_tool', 'args': {'flight_number': 'LY001', 'flight_date': '11/16/2025'}, 
'id': '6541a0cb-9efe-4ac2-8dda-4088ef4b49fe', 'type': 'tool_call'}], usage_metadata={'input_tokens': 727, 'output_tokens': 158, 'total_tokens': 885, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 120}}), ToolMessage(content='{"code": 1, "message": "success", "data": [{"origin_iata_code": "TLV", "originName": "Ben Gurion Airport TLV", "origin_airport": "4", "origin_time": "00:45", "destination_iata_code": "JFK", "destinationName": "John F. 
Kennedy International Airport ", "destination_airport": "167", "destination_time": "05:45", "date_departure": "16 Nov 2025", "date_arrival": "16 Nov 2025"}]}', name='flight_details_tool', id='a1f75631-091a-4101-9073-c86eedc09cc0', tool_call_id='6541a0cb-9efe-4ac2-8dda-4088ef4b49fe'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'format_flight_choice_tool', 'arguments': '{"flight_data": {"flight_details_tool_response": {"message": "success", "code": 1.0, "data": [{"destination_airport": "167", "destination_time": "05:45", "originName": "Ben Gurion Airport TLV", "origin_airport": "4", "date_departure": "16 Nov 2025", "origin_iata_code": "TLV", "origin_time": "00:45", "destination_iata_code": "JFK", "destinationName": "John F. Kennedy International Airport ", "date_arrival": "16 Nov 2025"}]}}}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--e7959d44-a3d1-4dc8-816f-cd1e50ecd246-0', tool_calls=[{'name': 'format_flight_choice_tool', 'args': {'flight_data': {'flight_details_tool_response': {'message': 'success', 'code': 1.0, 'data': [{'destination_airport': '167', 'destination_time': '05:45', 'originName': 'Ben Gurion Airport TLV', 'origin_airport': '4', 'date_departure': '16 Nov 2025', 'origin_iata_code': 'TLV', 'origin_time': '00:45', 'destination_iata_code': 'JFK', 'destinationName': 'John F. Kennedy International Airport ', 'date_arrival': '16 Nov 2025'}]}}}, 'id': '97c90c78-1f70-4b95-9a98-5ddb6d1339c0', 'type': 'tool_call'}], usage_metadata={'input_tokens': 909, 'output_tokens': 414, 'total_tokens': 1323, 'input_token_details': {'cache_read': 696}, 'output_token_details': {'reasoning': 253}}), ToolMessage(content='Departure:\nTLV   00:45\n16 Nov 2025\nBen Gurion Airport TLV\n\nArrival:\nJFK   05:45\n16 Nov 2025\nJohn F. Kennedy International Airport \n\nWhich do you want to choose: arrival or departure?', name='format_flight_choice_tool', id='7db92544-fd33-4ffa-a60a-06867edad5c5', tool_call_id='97c90c78-1f70-4b95-9a98-5ddb6d1339c0'), AIMessage(content=[{'type': 'text', 'text': 'Departure:\nTLV 00:45\n16 Nov 2025\nBen Gurion Airport TLV\n\nArrival:\nJFK 05:45\n16 Nov 2025\nJohn F. Kennedy International Airport\n\nWhich do you want to choose: arrival or departure?', 'extras': {'signature': 'Cq4GAdHtim8cSTmM+au/oZT1uFJQt2YjSa/r5avkJUVg4ZZrI3I34ymYQT+wpb2pCYKHSAThoO67jGh9W3CPEiy2cDo32emr7P9yRwAy5tABgvgzVRNdLlWIte7pPci1LZcHC5z374Y89hEWbIinI6aIm89MOP2y1v73icbhfXIk9DPakQLIoXxgclHSX6lUwVyIVuUbJGVgmi/RuN/a2Mfk6HF3tlVwmSaQlafyfkMUy9uEm8fcXc3yGZXsk/AHuXDJCct/4x3aIZE36sfY4QRmYK2ukmCqhZVa6Epb+Jw/2XtrgVaDycfh3JF67+xk8FwF7zhRAMAs+lXjHbyqj40lzUjNWPSdaChO0PetYLdcd8F+mkIo3firJ2EKSS3NbyECwmDoXrYVLd+cc9l5BRQcO9Sz8IOqd3jXqyrTYr6l7NRd14DhSHCfyDrIuIr3CD9MAlgje91VGeCGy91zmMPvVnaL51lZc1xlhQVwMhcEmm8HArKq+T9m0hB31MnWgmrVytZ8VJi7m7+/ktDp80jZXrnv7K9MO5wXA+ubC5UirDPCmUEQ074xS1FIV6iqEjXN+9gS5Vup3ieAifFHGsilQEgr5MesKbxDsnuerzOgF9w+ZONSTG8YNDPUdNxSIfqnzU7OtOX3IkP/AxCyMJkBuJB+huEVemOL+zWGhFXfFT0t5vFngp0rrKiOzbgCndGk8+KyU3mwy0I4i91oOHrOxqqJTrFroQQSWwZOgGRwvs7DDlYvYoYwuB89Ydu/IxuKSBazcKogaUC0accLryNyNKeAoUl0BscklssOhZDlgUKuDi7qW87Rtsl7vIfPGOekLQeGu6pqtP098cRN345RzEYPcOysPS1dHrU6QqIYu9+XmOY4aJMeeTrzKiZR+HLcM6axpZ5z8m3On3khtpgUvkD/skLwD/Fhr5jtYN2jkEEywxfyMT5cfHLxJGPtFTRpkIs27Luw+x5Ce8iP505/MFHnUI3cD5cHKvEqPLvpKIFItxtTnuaGRevZjz7xNmAe3SFo0z6+HSThApvGURWc7MAQpFhkNrf66dUuR8bi7bkcKUt/0mtgv0xyahtSbg=='}}], additional_kwargs={'function_call': {'name': 'get_formatted_transport_services', 'arguments': '{"airport_id": "4", "passenger_count": "4", "preferred_currency": "USD", "arrival_or_departure": "departure", "flight_data": {"flight_details_tool_response": {"message": "success", "code": 1.0, "data": [{"destination_airport": "167", "destination_time": "05:45", "originName": "Ben Gurion Airport TLV", "origin_iata_code": "TLV", "date_departure": "16 Nov 2025", "origin_airport": "4", "origin_time": "00:45", "destination_iata_code": "JFK", "destinationName": "John F. Kennedy International Airport ", "date_arrival": "16 Nov 2025"}]}}}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--eadb6a04-42f3-483d-b663-fb14870dbb7e-0', tool_calls=[{'name': 'get_formatted_transport_services', 'args': {'airport_id': '4', 'passenger_count': '4', 'preferred_currency': 'USD', 'arrival_or_departure': 'departure', 'flight_data': {'flight_details_tool_response': {'message': 'success', 'code': 1.0, 'data': [{'destination_airport': '167', 'destination_time': '05:45', 'originName': 'Ben Gurion Airport TLV', 'origin_iata_code': 'TLV', 'date_departure': '16 Nov 2025', 'origin_airport': '4', 'origin_time': '00:45', 'destination_iata_code': 'JFK', 'destinationName': 'John F. Kennedy International Airport ', 'date_arrival': '16 Nov 2025'}]}}}, 'id': 'a6abaed8-27fd-42b5-aa8d-5d55fa320a00', 'type': 'tool_call'}], usage_metadata={'input_tokens': 1164, 'output_tokens': 476, 'total_tokens': 1640, 'input_token_details': {'cache_read': 743}, 'output_token_details': {'reasoning': 219}}), ToolMessage(content="Available Transport Services:\n\n1. **Title:** Mercedes S Class (3 pax, 2-3 luggage), or similar - First Class\n   **Price:** $13\n**Description:**\nUltra Luxurious\nExclusive\nIntelligent\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 77 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n2. **Title:** Mercedes V Class (6 pax, 6-8 luggage), or similar - Business Class\n   **Price:** $7\n**Description:**\nBusiness Comfort\nSpacious\nSmart\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n3. **Title:** Mercedes Sprinter (19 pax, 1 luggage pp), or similar - Business Class\n   **Price:** $11\n**Description:**\nIdeal for Groups\nComfortable\nExtra luggage\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n4. **Title:** Mercedes Sprinter (15 pax, 1 luggage pp) or similar - VIP Class\n   **Price:** $17\n**Description:**\nIdeal for Groups\nBig Seats\nLuxury\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part 
thereof after 30 minutes\n\n==================================================\n\n5. **Title:** Luxury SUV Chevrolet Suburban 2023 (4 pax, 1 luggage pp), or similar - Business Class\n   **Price:** $8\n**Description:**\nUltra Luxurious\nSpacious\nExecutive Look\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n6. **Title:** Mercedes V Class with Armed Driver - Business Class\n   **Price:** $22\n**Description:**\nOpulent\nSecure\nChauffeured\n\n==================================================\n\nPlease select a transport service by typing the number (e.g., '1', '2', etc.)", name='get_formatted_transport_services', id='ea84de22-e902-4b1b-95a7-9927b2254d00', tool_call_id='a6abaed8-27fd-42b5-aa8d-5d55fa320a00'), AIMessage(content=[{'type': 'text', 'text': "Available Transport Services:\n\n1. **Title:** Mercedes S Class (3 pax, 2-3 luggage), or similar - First 
Class\n   **Price:** $13\n**Description:**\nUltra Luxurious\nExclusive\nIntelligent\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 77 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n2. **Title:** Mercedes V Class (6 pax, 6-8 luggage), or similar - Business Class\n   **Price:** $7\n**Description:**\nBusiness Comfort\nSpacious\nSmart\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n3. **Title:** Mercedes Sprinter (19 pax, 1 luggage pp), or similar - Business Class\n   **Price:** $11\n**Description:**\nIdeal for Groups\nComfortable\nExtra luggage\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n4. **Title:** Mercedes Sprinter (15 pax, 1 luggage pp) or similar - VIP Class\n   **Price:** $17\n**Description:**\nIdeal for Groups\nBig Seats\nLuxury\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n5. **Title:** Luxury SUV Chevrolet Suburban 2023 (4 pax, 1 luggage pp), or similar - Business Class\n  
 **Price:** $8\n**Description:**\nUltra Luxurious\nSpacious\nExecutive Look\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour 
or part thereof after 30 minutes\n\n==================================================\n\n6. **Title:** Mercedes V Class with Armed Driver - Business Class\n   **Price:** $22\n**Description:**\nOpulent\nSecure\nChauffeured\n\n==================================================\n\nPlease select a transport service by typing the number (e.g., '1', '2', etc.)", 'extras': {'signature': 'Cp4JAdHtim+IRFbV6EAZOmcK17svoTdtnlL+bUZI+55tgZGHhHk6o6pJK+xIMSoc06fKH675lEO4PNFtDkXrTmeQlNU3x9fNWoXRo76up/0pfcHqVSgGsJc2f2zd7oYhNTBNIJjwABO5QxuKemi/YKZRWOWRxzGqNT+YO0a1o3RwVIuYOy5Ha23/A6gYQwoEdSeS3BFitXeY/BSeKdJFYobiPcqE/FvUFoV2q3THhsp9zk/wv0kK0SdbOz+sNdpLEgBHItnhiuoAdmH2jOldZIgpvll5QdJCK19Ekw+pYR4tfb6NBQHhkPt28EUlwnh5pweQiAdKp3g2NnBWvrujvjbw1nWCRW1KIRkym4KYPw+0XlQivhAkOynghMMUcE1P8c1eipaGC5lT3gWWpCTLGrVsFcWMzK3qIkKjmYMxbWEHK/xf8Z+sFFC8fqku6NPEImydhx/HyZ8DiKmZblpH/Acwarb3ccOXMbJSOlYXW4ng+DW/kFlfqd8qgj2nARcROGs7cWmZd33eZXY+/WKonMwtw4fQXkj7wY9TvFV1r0DPyol4pR/Gwcu3DNFLQlf9pz7TLvFquXW3/1xZNwFfoqP4e7soVVm7qoMKh6LqYWHaXabpakC8UlZra5CQnuDCpSQifA/P41sCVa+Lkj6pPzC3qzVt8RZl/OQ816KvBKgq933tTU+kxJMR/jkcD4vQRlLJOGo6j+PeZGFW0ezlaY+wfXDgk/EiPcIzDCFwppQTM/5fmx6yxerTu5a33MjEfz+u+Sobt43VdUQgwPSyGmJ4dzIezkpyi1vqGJ04HWO8YG9LpVa3FWPH5sEeQGUNQEQaC1fAwsZT1spTUdib2njXEclYppaKIgaVnitJShdmTz2t+t/DJKjtclFfJiYsOSh6eoxHfg1RUeLjWCfQdQABTAEer/vHSYWG0NvYrTbIgKWzRmIAMuNkC+sGE6Rh34U92w0eTT3McPVfTFfWD4r5lM4SSSlGJDrrFyZXKesc/mhjMop+mUvecEmCxjTTwyu1i8lafUijshc7hMQ2aFs1KYQRWbvA9TgUeeAFHq0/YFidLnc111h63NI54XN2B+GRbUvsxnCE/iBIIn2bc+Sx1BZjgNIxi1qZzMxBmE8JlTqQ1INBBMS9cCI08BhTpCpYvLjkwqPYyWOBrH/Ex9gHdXiYrwce4OfOxi7QdmwmphseaFe0/Ak1ZSeEQsAqPuaNiMwP+586ftD99gUdr2+SYw/0mZLW7s/poH/xTGvTbdKPYen0eRGSscRmV3BY6WmftynHliLRRkLstVqTXGbn2fz5A5s7dk4jHtWqmB+L6ZRfAXAY/z23GrvpXfwEz7Dzi/aVoBPGpEkMyrLyVlhP8eHiJ6DKu42KEm1FwsUK+gfO8pa2S43DxwtxCLW0yiPagavK/Y8r6eDhyKkuh3sUcEHmBFhlMAoi3iYwAAZT/juNco9XBn1NFuUegQwGj8iPsm4i69BN7iM0N9Zu8NdVLesH2LcO1d8YwHgi116/cG4DgTZtAgUpRDsI1BL/ZnMx87qNiZRhaTVzVBT5UTCckTeERZDIFk83ulCbUUbs'}}], additional_kwargs={}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--6aa95d78-ad0f-432d-a8c3-9b58166c9bd0-0', usage_metadata={'input_tokens': 2003, 'output_tokens': 817, 'total_tokens': 2820, 'input_token_details': {'cache_read': 835}, 'output_token_details': {'reasoning': 266}})]}
2025-11-17 11:44:36 INFO Upgrade-Vip: 





🤖 Bot(b6e86e26-ea44-4312-b355-7b2449c21817): [{'type': 'text', 'text': "Available Transport Services:\n\n1. **Title:** Mercedes S Class (3 pax, 2-3 luggage), or similar - First Class\n   **Price:** $13\n**Description:**\nUltra Luxurious\nExclusive\nIntelligent\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 77 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n2. **Title:** Mercedes V Class (6 pax, 6-8 luggage), or similar - Business Class\n   **Price:** $7\n**Description:**\nBusiness Comfort\nSpacious\nSmart\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n3. **Title:** Mercedes Sprinter (19 pax, 1 luggage pp), or similar - Business Class\n   **Price:** $11\n**Description:**\nIdeal for Groups\nComfortable\nExtra luggage\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n4. **Title:** Mercedes Sprinter (15 pax, 1 luggage pp) or similar - VIP Class\n   **Price:** $17\n**Description:**\nIdeal for Groups\nBig Seats\nLuxury\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n5. **Title:** Luxury SUV Chevrolet Suburban 
2023 (4 pax, 1 luggage pp), or similar - Business Class\n   **Price:** $8\n**Description:**\nUltra Luxurious\nSpacious\nExecutive Look\nPer additional stop in the city 65 USD (invoiced separately)\n30 minutes waiting time included\nFor Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes\n\n==================================================\n\n6. **Title:** Mercedes V Class with Armed Driver - Business Class\n   **Price:** $22\n**Description:**\nOpulent\nSecure\nChauffeured\n\n==================================================\n\nPlease select a transport service by typing the number (e.g., '1', '2', etc.)", 'extras': {'signature': 'Cp4JAdHtim+IRFbV6EAZOmcK17svoTdtnlL+bUZI+55tgZGHhHk6o6pJK+xIMSoc06fKH675lEO4PNFtDkXrTmeQlNU3x9fNWoXRo76up/0pfcHqVSgGsJc2f2zd7oYhNTBNIJjwABO5QxuKemi/YKZRWOWRxzGqNT+YO0a1o3RwVIuYOy5Ha23/A6gYQwoEdSeS3BFitXeY/BSeKdJFYobiPcqE/FvUFoV2q3THhsp9zk/wv0kK0SdbOz+sNdpLEgBHItnhiuoAdmH2jOldZIgpvll5QdJCK19Ekw+pYR4tfb6NBQHhkPt28EUlwnh5pweQiAdKp3g2NnBWvrujvjbw1nWCRW1KIRkym4KYPw+0XlQivhAkOynghMMUcE1P8c1eipaGC5lT3gWWpCTLGrVsFcWMzK3qIkKjmYMxbWEHK/xf8Z+sFFC8fqku6NPEImydhx/HyZ8DiKmZblpH/Acwarb3ccOXMbJSOlYXW4ng+DW/kFlfqd8qgj2nARcROGs7cWmZd33eZXY+/WKonMwtw4fQXkj7wY9TvFV1r0DPyol4pR/Gwcu3DNFLQlf9pz7TLvFquXW3/1xZNwFfoqP4e7soVVm7qoMKh6LqYWHaXabpakC8UlZra5CQnuDCpSQifA/P41sCVa+Lkj6pPzC3qzVt8RZl/OQ816KvBKgq933tTU+kxJMR/jkcD4vQRlLJOGo6j+PeZGFW0ezlaY+wfXDgk/EiPcIzDCFwppQTM/5fmx6yxerTu5a33MjEfz+u+Sobt43VdUQgwPSyGmJ4dzIezkpyi1vqGJ04HWO8YG9LpVa3FWPH5sEeQGUNQEQaC1fAwsZT1spTUdib2njXEclYppaKIgaVnitJShdmTz2t+t/DJKjtclFfJiYsOSh6eoxHfg1RUeLjWCfQdQABTAEer/vHSYWG0NvYrTbIgKWzRmIAMuNkC+sGE6Rh34U92w0eTT3McPVfTFfWD4r5lM4SSSlGJDrrFyZXKesc/mhjMop+mUvecEmCxjTTwyu1i8lafUijshc7hMQ2aFs1KYQRWbvA9TgUeeAFHq0/YFidLnc111h63NI54XN2B+GRbUvsxnCE/iBIIn2bc+Sx1BZjgNIxi1qZzMxBmE8JlTqQ1INBBMS9cCI08BhTpCpYvLjkwqPYyWOBrH/Ex9gHdXiYrwce4OfOxi7QdmwmphseaFe0/Ak1ZSeEQsAqPuaNiMwP+586ftD99gUdr2+SYw/0mZLW7s/poH/xTGvTbdKPYen0eRGSscRmV3BY6WmftynHliLRRkLstVqTXGbn2fz5A5s7dk4jHtWqmB+L6ZRfAXAY/z23GrvpXfwEz7Dzi/aVoBPGpEkMyrLyVlhP8eHiJ6DKu42KEm1FwsUK+gfO8pa2S43DxwtxCLW0yiPagavK/Y8r6eDhyKkuh3sUcEHmBFhlMAoi3iYwAAZT/juNco9XBn1NFuUegQwGj8iPsm4i69BN7iM0N9Zu8NdVLesH2LcO1d8YwHgi116/cG4DgTZtAgUpRDsI1BL/ZnMx87qNiZRhaTVzVBT5UTCckTeERZDIFk83ulCbUUbs'}}]




🤖 Bot: Available Transport Services:

1. **Title:** Mercedes S Class (3 pax, 2-3 luggage), or similar - First Class
   **Price:** $13
**Description:**
Ultra Luxurious
Exclusive
Intelligent
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 77 USD waiting time per hour or part thereof after 30 minutes

==================================================

2. **Title:** Mercedes V Class (6 pax, 6-8 luggage), or similar - Business Class
   **Price:** $7
**Description:**
Business Comfort
Spacious
Smart
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

3. **Title:** Mercedes Sprinter (19 pax, 1 luggage pp), or similar - Business Class
   **Price:** $11
**Description:**
Ideal for Groups
Comfortable
Extra luggage
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

4. **Title:** Mercedes Sprinter (15 pax, 1 luggage pp) or similar - VIP Class
   **Price:** $17
**Description:**
Ideal for Groups
Big Seats
Luxury
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

5. **Title:** Luxury SUV Chevrolet Suburban 2023 (4 pax, 1 luggage pp), or similar - Business Class
   **Price:** $8
**Description:**
Ultra Luxurious
Spacious
Executive Look
Per additional stop in the city 65 USD (invoiced separately)
30 minutes waiting time included
For Arrival and Departure pickups - 65 USD waiting time per hour or part thereof after 30 minutes

==================================================

6. **Title:** Mercedes V Class with Armed Driver - Business Class
   **Price:** $22
**Description:**
Opulent
Secure
Chauffeured

==================================================

Please select a transport service by typing the number (e.g., '1', '2', etc.)
You:

--------