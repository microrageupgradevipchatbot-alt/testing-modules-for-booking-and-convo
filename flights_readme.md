### flights.py

- how to run :
  open .venv by running this command in terminal if it is not open already:
  .\.venv\Scripts\Activate
  then simply press the play button of Visual studio

---
- what it do:
  it calls the flight details endpoint
  only takes relevant field from api endpoint not whole json
  and format the response of json for the user and show it .
---

- Test Input:
   flight number ly001 and date 11/16/25.

---
- sample output:

UpgradeVIP Flight Bot (type 'exit' to quit)

You: flight number ly001 and date 11/16/25

2025-11-17 11:01:22 INFO Upgrade-Vip: 📥 Messages sending to llm: [{'role': 'user', 'content': 'flight number ly001 and date 11/16/25'}]

2025-11-17 11:01:24 INFO Upgrade-Vip: 🛫 Calling flight details API with parameters:

2025-11-17 11:01:24 INFO Upgrade-Vip:    - Flight Number: LY001

2025-11-17 11:01:24 INFO Upgrade-Vip:    - Flight Date: 11/16/2025

2025-11-17 11:01:24 INFO Upgrade-Vip: 🌐 Calling Production endpoint: https://order.dev.upgradevip.com/api/v1/get_flight_details?flight_number=LY001&flightdate=11/16/2025


2025-11-17 11:01:25 INFO Upgrade-Vip: ✅ Successfully connected to flight details API (Production) : {'code': 1, 'm
essage': 'success', 'data': [{'flight_no': 'LY001', 'is_both': 2, 'airline': 'El Al Israel Airlines', 'airline_id': '503', 'origin': 'LLBG', 'origin_time': '00:45', 'destination': 'KJFK', 'origin_iata_code': 'TLV', 'destination_iata_code': 'JFK', 'org_hr': '00', 'org_mn': '45', 'des_hr': '05', 'des_mn': '45', 'date_arrival': '16 Nov 2025', 
'time_arrival': '05:45', 'date_departure': '16 Nov 2025', 'destination_time': '05:45', 'destinationName': 'John F. Kennedy International Airport ', 'originName': 'Ben Gurion Airport TLV', 'travel_type': 'arrival', 'airport': '167', 'origin_airport_name': 'Ben Gurion Airport TLV', 'origin_airport_lat': '32.006833306', 'origin_airport_long': 
'34.885329792', 'origin_airport': '4', 'destination_airport_name': 'John F. Kennedy International Airport JFK', 'destination_airport_lat': '40.6399278', 'destination_airport_long': '-73.7786925', 'destination_airport': '167', 'status': 1}]}


2025-11-17 11:01:26 INFO Upgrade-Vip: 🚪 Inside Formatting flight choice message function


2025-11-17 11:01:26 INFO Upgrade-Vip: ✈️ Formatted flight choice message: Departure:
TLV   00:45
16 Nov 2025
Ben Gurion Airport TLV

Arrival:
JFK   05:45
16 Nov 2025
John F. Kennedy International Airport

Which do you want to choose: arrival or departure?


2025-11-17 11:01:28 INFO Upgrade-Vip: 🔄 Agent response: {'messages': [HumanMessage(content='flight number ly001 and date 11/16/25', additional_kwargs={}, response_metadata={}, id='f3edbd80-08b4-4ee1-accc-e3ab27e4463c'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'flight_details_tool', 'arguments': '{"flight_number": "LY001", "flight_date": "11/16/2025"}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--53d6a905-4eb5-464e-a636-77ee7555910c-0', tool_calls=[{'name': 'flight_details_tool', 'args': {'flight_number': 'LY001', 'flight_date': '11/16/2025'}, 'id': 'a80df7cd-e78b-46db-91ba-86ec9b971605', 'type': 'tool_call'}], usage_metadata={'input_tokens': 256, 'output_tokens': 101, 'total_tokens': 357, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 63}}), ToolMessage(content='{"code": 1, "message": "success", "data": [{"origin_iata_code": "TLV", "originName": "Ben Gurion Airport TLV", "origin_airport": "4", "origin_time": "00:45", "destination_iata_code": "JFK", "destinationName": "John F. Kennedy International Airport ", "destination_airport": "167", "destination_time": "05:45", "date_departure": "16 Nov 2025", "date_arrival": "16 Nov 2025"}]}', name='flight_details_tool', id='5d7e7d8d-a484-4de2-bb6c-a35431fb60b6', tool_call_id='a80df7cd-e78b-46db-91ba-86ec9b971605'), AIMessage(content='', additional_kwargs={'function_call': {'name': 'format_flight_choice_tool', 'arguments': '{"flight_data": {"flight_details_tool_response": {"message": "success", "code": 1.0, "data": [{"destination_airport": "167", "destination_time": "05:45", "originName": "Ben Gurion Airport TLV", "origin_airport": "4", "date_departure": "16 Nov 2025", "destination_iata_code": "JFK", "origin_time": "00:45", "destinationName": "John F. Kennedy International Airport ", "origin_iata_code": "TLV", "date_arrival": "16 Nov 2025"}]}}}'}}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--d5c1f935-5146-45db-8cc9-a5b724ce856d-0', tool_calls=[{'name': 'format_flight_choice_tool', 'args': {'flight_data': {'flight_details_tool_response': {'message': 'success', 'code': 1.0, 'data': [{'destination_airport': '167', 'destination_time': '05:45', 'originName': 'Ben Gurion Airport TLV', 'origin_airport': '4', 'date_departure': '16 Nov 2025', 'destination_iata_code': 'JFK', 'origin_time': '00:45', 'destinationName': 'John F. Kennedy International Airport ', 'origin_iata_code': 'TLV', 'date_arrival': '16 Nov 2025'}]}}}, 'id': '2cfcea3d-4282-461b-8446-48435d1b5e09', 'type': 'tool_call'}], usage_metadata={'input_tokens': 438, 'output_tokens': 161, 'total_tokens': 599, 'input_token_details': {'cache_read': 0}}), ToolMessage(content='Departure:\nTLV   00:45\n16 Nov 2025\nBen Gurion Airport TLV\n\nArrival:\nJFK   05:45\n16 Nov 2025\nJohn F. Kennedy International Airport \n\nWhich do you want to choose: arrival or departure?', name='format_flight_choice_tool', id='ca5516ae-d69c-447b-92b3-c0b2f717d6b6', tool_call_id='2cfcea3d-4282-461b-8446-48435d1b5e09'), AIMessage(content=[{'type': 'text', 'text': 'Departure:\nTLV   00:45\n16 Nov 2025\nBen Gurion Airport TLV\n\nArrival:\nJFK   05:45\n16 Nov 2025\nJohn F. Kennedy International Airport \n\nWhich do you want to choose: arrival or departure?', 'extras': {'signature': 'Cr4EAdHtim85tCgyZTukqrw3Kdft9/kTtOby/iHC6NUTwlJymEDwv1Gqwt/6Gzyy0Mm/np8iA3/rGT0M7+i/7curl+sAGFHb365DidfzXi0+vRvrAm8u8qBWy3RfwsrF4TMwlpyuvLEsJKQlpgqO0eBJErrCSG51cdSy2DFPLnbfcvomdZxBFVn22ygeEF321nDxHgu5d96NWs9Nv+vqfygxN6yiGnnxPH7BZNuK3Cusj5JSYHd5IhBhUaVS/AXjNnZKTYMiyTD76V5zl/nI6cEabbaPp0Fi8+1uNgdFDF7b+XHZPHkWJISqo0Dhrr59dBCIJAtZYFxehiVwkjRt0ffUbfCLiFcHbAqle3jqY+61d09xNnluhZZTPo66k0If6J1NNxyPThBRgRArjpFMxnelEz/JfLIoyH2fYCww8dqSjEHjz8RebWdqNh3VLEcqfuMLl0++5iqxSzwgVcfUxVI93P4ebP6Lvcvo+pDlYD9wEZQmAxJn83CgevTacz/sl2uZ2FuGiSWEwGP02CF66RLRNs/+5BfCHgxgA/uNAMmuyc7pEFpRbW5p/8BoT1vB0Con9qbtr11LFrBlchL1beoCgVUqvG3IfKqZ4A/Ek1vfU8YtpL46xKvsq5yuSCq4W4000uoCUeiTguGxW2TmaB1R9RhhpEesSaHOsAJkun/CZrCIb85BdcD5uuLLJNnBgV0Mkc5wUqWxUZFZAj+j+aM3LIWNi+YeSS4UO0HeX0wnfi+zDjeyFA7uqqja4VfOng=='}}], additional_kwargs={}, response_metadata={'prompt_feedback': {'block_reason': 0, 'safety_ratings': []}, 'finish_reason': 'STOP', 'model_name': 'gemini-2.5-flash', 'safety_ratings': [], 'grounding_metadata': {}, 'model_provider': 'google_genai'}, id='lc_run--35bb1dcc-c7bb-463c-95c9-616d061aaade-0', usage_metadata={'input_tokens': 693, 'output_tokens': 191, 'total_tokens': 884, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 124}})]}
2025-11-17 11:01:28 INFO Upgrade-Vip: 🤖 Bot(73e1d057-2798-4ba1-92df-02579c0b0236): [{'type': 'text', 'text': 'Departure:\nTLV   00:45\n16 Nov 2025\nBen Gurion Airport TLV\n\nArrival:\nJFK   05:45\n16 Nov 2025\nJohn F. Kennedy International Airport \n\nWhich do you want to choose: arrival or departure?', 'extras': {'signature': 'Cr4EAdHtim85tCgyZTukqrw3Kdft9/kTtOby/iHC6NUTwlJymEDwv1Gqwt/6Gzyy0Mm/np8iA3/rGT0M7+i/7curl+sAGFHb365DidfzXi0+vRvrAm8u8qBWy3RfwsrF4TMwlpyuvLEsJKQlpgqO0eBJErrCSG51cdSy2DFPLnbfcvomdZxBFVn22ygeEF321nDxHgu5d96NWs9Nv+vqfygxN6yiGnnxPH7BZNuK3Cusj5JSYHd5IhBhUaVS/AXjNnZKTYMiyTD76V5zl/nI6cEabbaPp0Fi8+1uNgdFDF7b+XHZPHkWJISqo0Dhrr59dBCIJAtZYFxehiVwkjRt0ffUbfCLiFcHbAqle3jqY+61d09xNnluhZZTPo66k0If6J1NNxyPThBRgRArjpFMxnelEz/JfLIoyH2fYCww8dqSjEHjz8RebWdqNh3VLEcqfuMLl0++5iqxSzwgVcfUxVI93P4ebP6Lvcvo+pDlYD9wEZQmAxJn83CgevTacz/sl2uZ2FuGiSWEwGP02CF66RLRNs/+5BfCHgxgA/uNAMmuyc7pEFpRbW5p/8BoT1vB0Con9qbtr11LFrBlchL1beoCgVUqvG3IfKqZ4A/Ek1vfU8YtpL46xKvsq5yuSCq4W4000uoCUeiTguGxW2TmaB1R9RhhpEesSaHOsAJkun/CZrCIb85BdcD5uuLLJNnBgV0Mkc5wUqWxUZFZAj+j+aM3LIWNi+YeSS4UO0HeX0wnfi+zDjeyFA7uqqja4VfOng=='}}]

🤖 Bot: Departure:
TLV   00:45
16 Nov 2025
Ben Gurion Airport TLV

Arrival:
JFK   05:45
16 Nov 2025
John F. Kennedy International Airport

Which do you want to choose: arrival or departure?

------------------------------------------------------------
