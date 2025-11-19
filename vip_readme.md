### vip.py

- how to run :
  open .venv by running this command in terminal if it is not open already:
  .\.venv\Scripts\Activate
  then simply press the play button of Visual studio
---
- what it do:
  it calls the flight details endpoint
  and format the response of json for the user and show it .
  and then takes currency and no.of adults
  call get vip services ednpoint
  then call format tool to format the json 
  and show cards of those services to the user
Additional feature:
1. no.of adults matters as the vip services price vary on this 
      prices are not fixed
      they based on no.of adults i.e adults:2 so price 301 if 4 price 401etc

2. Symbol of currency according to the user preffered currency he selected
3. also checks whether no.of adults are zero or in negative or more than 10 
   if yes it will re ask to enter value in b/w 1-10
   as in json response it deals with adult_1 ....adult_10 only.
4. only takes relevant field from api endpoint not whole json
---

- Test Input:
   flight number ly001 and date 11/16/25 . departure, currency USD , no.of adults : 5 .

---

- sample output:

You: flight number ly001 and date 11/16/25 . departure, currency USD , no.of adults : 5 .
2025-11-17 11:10:48 INFO Upgrade-Vip: 📥 Messages sending to llm: [{'role': 'user', 'content': 'flight number ly001 and date 11/16/25 . departure, currency USD , no.of adults : 5 .'}]
2025-11-17 11:10:49 INFO Upgrade-Vip: 🛫 Calling flight details API with parameters:
2025-11-17 11:10:49 INFO Upgrade-Vip:    - Flight Number: ly001
2025-11-17 11:10:49 INFO Upgrade-Vip:    - Flight Date: 11/16/2025
2025-11-17 11:10:49 INFO Upgrade-Vip: 🌐 Calling Production endpoint: https://order.dev.upgradevip.com/api/v1/get_flight_details?flight_number=ly001&flightdate=11/16/2025
2025-11-17 11:10:51 INFO Upgrade-Vip: ✅ Successfully connected to flight details API (Production) : {'code': 1, 'm
essage': 'success', 'data': [{'flight_no': 'ly001', 'is_both': 2, 'airline': 'El Al Israel Airlines', 'airline_id': '503', 'origin': 'LLBG', 'origin_time': '00:45', 'destination': 'KJFK', 'origin_iata_code': 'TLV', 'destination_iata_code': 'JFK', 'org_hr': '00', 'org_mn': '45', 'des_hr': '05', 'des_mn': '45', 'date_arrival': '16 Nov 2025', 
'time_arrival': '05:45', 'date_departure': '16 Nov 2025', 'destination_time': '05:45', 'destinationName': 'John F. Kennedy International Airport ', 'originName': 'Ben Gurion Airport TLV', 'travel_type': 'arrival', 'airport': '167', 'origin_airport_name': 'Ben Gurion Airport TLV', 'origin_airport_lat': '32.006833306', 'origin_airport_long': 
'34.885329792', 'origin_airport': '4', 'destination_airport_name': 'John F. Kennedy International Airport JFK', 'destination_airport_lat': '40.6399278', 'destination_airport_long': '-73.7786925', 'destination_airport': '167', 'status': 1}]}
2025-11-17 11:10:52 INFO Upgrade-Vip: 🚪 Inside Formatting flight choice message function
2025-11-17 11:10:52 INFO Upgrade-Vip: ✈️ Formatted flight choice message: Departure:
TLV   00:45
16 Nov 2025
Ben Gurion Airport TLV

Arrival:
JFK   05:45
16 Nov 2025
John F. Kennedy International Airport

Which do you want to choose: arrival or departure?
2025-11-17 11:10:54 INFO Upgrade-Vip: 🛎️ Calling VIP services API - airport_id=4, travel_type=depar ture, currency
=USD
2025-11-17 11:10:54 INFO Upgrade-Vip: 🌐 Calling Production endpoint: https://order.dev.upgradevip.com/api/v1/vip_services?airport_id=4&travel_type=departure&currency=USD&service_id=None
2025-11-17 11:10:55 INFO Upgrade-Vip: ✅ Successfully connected to VIP services API (Production)
2025-11-17 11:10:55 INFO Upgrade-Vip: 🚪 Inside Formatting vip_services function
2025-11-17 11:10:55 INFO Upgrade-Vip: ✈️ Formatted VIP services message: Available VIP Services:

1. Title: **None**
   PRICE: $301

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Security and check-in at VIP hall
  Fast track passport services
  Designated VIP line for hand luggage security

==================================================

2. Title: **EasyFlow**
   PRICE: $270

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Meeting point: Ground floor entrance 1 terminal 3
  Fast track: Yes
  Service details: Fast track security check and passport control
  Upto 4pcs luggage assistance
  Luggage assistance: Yes
  Lounge Access: If passenger has access
  Farewell: Passport control

==================================================

3. Title: **Arbel Fast-Track**
   PRICE: $1022

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Escorted through security check and to lounge
  Check-in and passport control while in lounge
  After check in vehicle to the gate or to duty free

==================================================

4. Title: **Full Arbel**
   PRICE: $2131

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Escorted to lounge for security check
  Check-in and passport control while in lounge
  Light food and drink refreshments
  Stay until the boarding opens
  Private vehicle to plane or boarding gate
  2 hours max stay in lounge and 4 passengers max per booking

==================================================


2025-11-17 11:10:58 INFO Upgrade-Vip: 🔄 Agent response: {'messages': [HumanMessage(content='flight number ly001 and date 11/16/25 . departure, currency USD , no.of adults : 5 .', additional_kwargs={}, response_metadata={}, id='824baf10-d85e-4a89-a0d9-00292a46f125'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'flight_details_tool', 'arguments': '{"flight_number": "ly001", "flight_date": "11/16/2025"}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--f4b68113-8d21-4041-a14f-d6feb0a803b6-0', tool_calls=[{'name': 'flight_details_tool', 'args': {'flight_number': 'ly001', 'flight_date': '11/16/2025'}, 'id': '7661e243-4746-468e-a682-4092d6950588', 'type': 'tool_call'}], usage_metadata={'input_tokens': 719, 'output_tokens': 83, 'total_tokens': 802, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 45}}), ToolMessage(content='{"code": 1, "message": "success", "data": [{"origin_iata_code": "TLV", "originName": "Ben Gurion Airport TLV", "origin_airport": "4", "origin_time": "00:45", "destination_iata_code": "JFK", "destinationName": "John F. Kennedy International Airport ", "destination_airport": "167", "destination_time": "05:45", "date_departure": "16 Nov 2025", "date_arrival": "16 Nov 2025"}]}', name='flight_details_tool', id='c7cd7b4f-0ba7-43be-b5ea-84edd49c22b6', tool_call_id='7661e243-4746-468e-a682-4092d6950588'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'format_flight_choice_tool', 'arguments': '{"flight_data": {"flight_details_tool_response": {"message": "success", "code": 1.0, "data": [{"destination_airport": "167", "destination_time": "05:45", "originName": "Ben Gurion Airport TLV", "origin_iata_code": "TLV", "date_departure": "16 Nov 2025", "origin_airport": "4", "origin_time": "00:45", "destinationName": "John F. Kennedy International Airport ", "destination_iata_code": "JFK", "date_arrival": "16 Nov 2025"}]}}}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--2a0a1f91-867d-4317-9acd-a97b2ae7b7f7-0', tool_calls=[{'name': 'format_flight_choice_tool', 'args': {'flight_data': {'flight_details_tool_response': {'message': 'success', 'code': 1.0, 'data': [{'destination_airport': '167', 'destination_time': '05:45', 'originName': 'Ben Gurion Airport TLV', 'origin_iata_code': 'TLV', 'date_departure': '16 Nov 2025', 'origin_airport': '4', 'origin_time': '00:45', 'destinationName': 'John F. Kennedy International Airport ', 'destination_iata_code': 'JFK', 'date_arrival': '16 Nov 2025'}]}}}, 'id': '9c27fb3f-e0ef-43ec-8212-2aaf130b283e', 'type': 'tool_call'}], usage_metadata={'input_tokens': 901, 'output_tokens': 161, 'total_tokens': 1062, 'input_token_details': {'cache_read': 694}}), ToolMessage(content='Departure:\nTLV   00:45\n16 Nov 2025\nBen Gurion Airport TLV\n\nArrival:\nJFK   05:45\n16 Nov 2025\nJohn F. Kennedy International Airport \n\nWhich do you want to choose: arrival or departure?', name='format_flight_choice_tool', id='5d39ef0b-2f7b-4a28-b454-4373e78189c8', tool_call_id='9c27fb3f-e0ef-43ec-8212-2aaf130b283e'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'get_formatted_vip_services', 'arguments': '{"airport_id": "4", "travel_type": "departure", "currency": "USD", "passenger_count": "5", "flight_data": {"flight_details_tool_response": {"message": "success", "code": 1.0, "data": [{"destination_airport": "167", "destination_time": "05:45", "originName": "Ben Gurion Airport TLV", "origin_iata_code": "TLV", "date_departure": "16 Nov 2025", "destination_iata_code": "JFK", "destinationName": "John F. Kennedy International Airport ", "origin_time": "00:45", "origin_airport": "4", "date_arrival": "16 Nov 2025"}]}}}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': 
[], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--f300db05-bb5a-4566-89e4-da3b5f8ac127-0', tool_calls=[{'name': 'get_formatted_vip_services', 'args': {'airport_id': '4', 'travel_type': 'departure', 'currency': 'USD', 'passenger_count': '5', 'flight_data': {'flight_details_tool_response': {'message': 'success', 'code': 1.0, 'data': [{'destination_airport': '167', 'destination_time': '05:45', 'originName': 'Ben Gurion Airport TLV', 'origin_iata_code': 'TLV', 'date_departure': '16 Nov 2025', 'destination_iata_code': 'JFK', 'destinationName': 'John F. Kennedy International Airport ', 'origin_time': '00:45', 'origin_airport': '4', 'date_arrival': '16 Nov 2025'}]}}}, 'id': 'ede142b1-6caf-4fa1-8cf5-26e744e397aa', 'type': 'tool_call'}], usage_metadata={'input_tokens': 
1156, 'output_tokens': 404, 'total_tokens': 1560, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 217}}), ToolMessage(content="Available VIP Services:\n\n1. Title: **None**\n   PRICE: $301\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Security and check-in at VIP hall\n  Fast track passport services\n  Designated VIP line for hand luggage security\n\n==================================================\n\n2. Title: **EasyFlow**\n   PRICE: $270\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The 
Flight\n\n**Description:**\n  Meeting point: Ground floor entrance 1 terminal 3\n  Fast track: Yes\n  Service details: Fast track security check and passport control\n  Upto 4pcs luggage assistance\n  Luggage assistance: Yes\n  
Lounge Access: If passenger has access\n  Farewell: Passport control\n\n==================================================\n\n3. Title: **Arbel Fast-Track**\n   PRICE: $1022\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Escorted through security check and to lounge\n  Check-in and passport control while in lounge\n  After check in vehicle to the gate or to duty free\n\n==================================================\n\n4. Title: **Full Arbel**\n   PRICE: $2131\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Escorted to lounge for security check\n  Check-in and passport control while in lounge\n  Light food and drink refreshments\n  Stay until the boarding opens\n  Private vehicle to plane or boarding gate\n  2 hours max stay in lounge and 4 passengers max per booking\n\n==================================================\n\nPlease select a service by typing the number (e.g., '1', '2', etc.)", name='get_formatted_vip_services', id='bc1b3dc9-bac6-4687-b434-1e9f8464c55a', tool_call_id='ede142b1-6caf-4fa1-8cf5-26e744e397aa'), AIMessage(content=[{'type': 'text', 'text': "Available VIP Services:\n\n1. Title: **None**\n   PRICE: $301\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Security and check-in at VIP hall\n  Fast track passport services\n  Designated VIP line for hand luggage security\n\n==================================================\n\n2. Title: **EasyFlow**\n   PRICE: $270\n\n**Cancellations and 
modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Meeting point: Ground floor entrance 1 terminal 3\n  Fast track: Yes\n  Service details: Fast track security check and passport control\n  Upto 4pcs luggage assistance\n  Luggage assistance: Yes\n  Lounge Access: If passenger has access\n  Farewell: Passport control\n\n==================================================\n\n3. Title: **Arbel Fast-Track**\n   PRICE: $1022\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Escorted through security check and to lounge\n  Check-in and passport control while in lounge\n  After check in vehicle to the gate or to duty free\n\n==================================================\n\n4. Title: **Full Arbel**\n   PRICE: $2131\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Escorted to lounge for security check\n  Check-in and passport control while in lounge\n  Light food and drink refreshments\n  Stay until the boarding opens\n  Private vehicle to plane or boarding gate\n  2 hours max stay in lounge and 4 passengers max per booking\n\n==================================================\n\nPlease select a service by typing the number (e.g., '1', '2', etc.)", 'extras': {'signature': 'CoEHAdHtim+kyet5XLATJ5BhvMUVhXmX8MBNeuie+/Y19DmQ8Uwm4JT2Qwe7ad8VnAgrrF6As2XhoucjD+mUIra6CjqMd1ob9VPLEQxmrkk4cN+1O9I3+dkysSYU3lIyEU2Zc0jJdI267NARhOoq9ER3LGyITth9yu4DgkAF/beZL3Rj4pAyHC8gF4Ck0DeZiJcRSbqaL22lmlAmakYsqEqegX1lmilmyxRIbRW+VNtx64ThlN17/RNnEd2CcGcO+mc4lakMzsppOxKS4mmL5luygXTBJ8zS4E+Y/snNIJXI+eRVOwy1LIWHJpK9rYWs59oKwEgLTXsbhRzOFHUtMAl3sYWk9KDpLR5DpvM464ahVMOs8RYcAKinI2DGufXVy83TP7/waj7MlTU1cj4WjD0V6h6Ft71njEEXLPDpy1QjBUGxN7/t0//oSIcacXoW8vSIonQmNlI9GVPmrryhAot1gUb+swWFhW7PqKxfxPyBXODrq1oQEyzY3LTQp0L8kEqGURL+luumBDHaIoVdMRHYnQApRgSM87GLvFr5El5E0B7vdMa2eHgH4Nzf1P9n/2hYAQuUFJSZhp1ADizyX81lxdg0Agm8YaD/ivJIDACE+qVLJx8CrnRPH/6+pqpg4jLRs/UY5AWQQi6XoJSIFLdwxnjxFeSHuHFXo2SsuISYKYWZEeQuFhnaAftFkA8iB1NMOOgs3jmqAJJLHEPk4iYfuOtgxdxINTJf+N+aDNJ2a7m8NejnxSoFJ9n0/wstv7StJ37w/b1EBJMwM2On/Pc2Ms6L2pDeCP2mnoH5hH5un23irCscScH88Nl02ZpbvK9iRilgD65ED8luTT/tlor9qo2p0vJMgCd/WX+fjxc02yN7rp6R7nkpjlDjUa7dY2yd3KVcP8G/UktffEfwErVw4MRVNQuVtNxrP8H3746lbdTmdqWH6fcHFNZ7DQOhoN982SkaTVc0P8ZVbPaUPtRf4XePlmdlNj429VbRA1hzKQVpffwaJk04S5+zQ5Af+sEhrPawbfysNDEMw8o5ayqi81BbOIOKtcVxpQ9NRc/lhgDiDvI7nWaf/3dsxgNad7f9S0U6KaFeVyles2Au00ej1Hy3iR4YnhmyK/VY6ioG5Fjaw2gpp2GpIiN27343cqDixOb//+CmD/FByGPtQunLQnbMDJ9on5g91Je7aZfegoe9'}}], additional_kwargs={}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--0a0afd69-c71e-4faa-b58f-90a3d3656df8-0', usage_metadata={'input_tokens': 1864, 'output_tokens': 624, 'total_tokens': 2488, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 199}})]}
2025-11-17 11:10:58 INFO Upgrade-Vip: 

🤖 Bot(0d74f61b-4804-49f8-af4b-e824fb917c91): [{'type': 'text', 'text': "Available VIP Services:\n\n1. Title: **None**\n   PRICE: $301\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Security and check-in at VIP hall\n  Fast track passport services\n  Designated VIP line for hand luggage security\n\n==================================================\n\n2. Title: **EasyFlow**\n   PRICE: $270\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Meeting point: Ground floor entrance 1 terminal 3\n  Fast track: Yes\n  Service details: Fast track security check and passport control\n  Upto 4pcs luggage assistance\n 
 Luggage assistance: Yes\n  Lounge Access: If passenger has access\n  Farewell: Passport control\n\n==================================================\n\n3. Title: **Arbel Fast-Track**\n   PRICE: $1022\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n 
 Escorted through security check and to lounge\n  Check-in and passport control while in lounge\n  After check in 
vehicle to the gate or to duty free\n\n==================================================\n\n4. Title: **Full Arbel**\n   PRICE: $2131\n\n**Cancellations and modifications:**\n  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight\n\n**Description:**\n  Escorted to lounge for security check\n  Check-in and passport control while in lounge\n  Light food and drink refreshments\n  Stay until the boarding opens\n  Private vehicle to plane or boarding gate\n  2 hours max stay in lounge and 4 passengers max per booking\n\n==================================================\n\nPlease select a service by typing the number (e.g., '1', '2', etc.)", 'extras': {'signature': 'CoEHAdHtim+kyet5XLATJ5BhvMUVhXmX8MBNeuie+/Y19DmQ8Uwm4JT2Qwe7ad8VnAgrrF6As2XhoucjD+mUIra6CjqMd1ob9VPLEQxmrkk4cN+1O9I3+dkysSYU3lIyEU2Zc0jJdI267NARhOoq9ER3LGyITth9yu4DgkAF/beZL3Rj4pAyHC8gF4Ck0DeZiJcRSbqaL22lmlAmakYsqEqegX1lmilmyxRIbRW+VNtx64ThlN17/RNnEd2CcGcO+mc4lakMzsppOxKS4mmL5luygXTBJ8zS4E+Y/snNIJXI+eRVOwy1LIWHJpK9rYWs59oKwEgLTXsbhRzOFHUtMAl3sYWk9KDpLR5DpvM464ahVMOs8RYcAKinI2DGufXVy83TP7/waj7MlTU1cj4WjD0V6h6Ft71njEEXLPDpy1QjBUGxN7/t0//oSIcacXoW8vSIonQmNlI9GVPmrryhAot1gUb+swWFhW7PqKxfxPyBXODrq1oQEyzY3LTQp0L8kEqGURL+luumBDHaIoVdMRHYnQApRgSM87GLvFr5El5E0B7vdMa2eHgH4Nzf1P9n/2hYAQuUFJSZhp1ADizyX81lxdg0Agm8YaD/ivJIDACE+qVLJx8CrnRPH/6+pqpg4jLRs/UY5AWQQi6XoJSIFLdwxnjxFeSHuHFXo2SsuISYKYWZEeQuFhnaAftFkA8iB1NMOOgs3jmqAJJLHEPk4iYfuOtgxdxINTJf+N+aDNJ2a7m8NejnxSoFJ9n0/wstv7StJ37w/b1EBJMwM2On/Pc2Ms6L2pDeCP2mnoH5hH5un23irCscScH88Nl02ZpbvK9iRilgD65ED8luTT/tlor9qo2p0vJMgCd/WX+fjxc02yN7rp6R7nkpjlDjUa7dY2yd3KVcP8G/UktffEfwErVw4MRVNQuVtNxrP8H3746lbdTmdqWH6fcHFNZ7DQOhoN982SkaTVc0P8ZVbPaUPtRf4XePlmdlNj429VbRA1hzKQVpffwaJk04S5+zQ5Af+sEhrPawbfysNDEMw8o5ayqi81BbOIOKtcVxpQ9NRc/lhgDiDvI7nWaf/3dsxgNad7f9S0U6KaFeVyles2Au00ej1Hy3iR4YnhmyK/VY6ioG5Fjaw2gpp2GpIiN27343cqDixOb//+CmD/FByGPtQunLQnbMDJ9on5g91Je7aZfegoe9'}}]
🤖 Bot: Available VIP Services:

1. Title: **None**
   PRICE: $301

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Security and check-in at VIP hall
  Fast track passport services
  Designated VIP line for hand luggage security

==================================================

2. Title: **EasyFlow**
   PRICE: $270

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Meeting point: Ground floor entrance 1 terminal 3
  Fast track: Yes
  Service details: Fast track security check and passport control
  Upto 4pcs luggage assistance
  Luggage assistance: Yes
  Lounge Access: If passenger has access
  Farewell: Passport control

==================================================

3. Title: **Arbel Fast-Track**
   PRICE: $1022

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Escorted through security check and to lounge
  Check-in and passport control while in lounge
  After check in vehicle to the gate or to duty free

==================================================

4. Title: **Full Arbel**
   PRICE: $2131

**Cancellations and modifications:**
  Cancellations and modifications allowed: Upto 48 Hours Prior To The Flight

**Description:**
  Escorted to lounge for security check
  Check-in and passport control while in lounge
  Light food and drink refreshments
  Stay until the boarding opens
  Private vehicle to plane or boarding gate
  2 hours max stay in lounge and 4 passengers max per booking

==================================================

Please select a service by typing the number (e.g., '1', '2', etc.)
You:

