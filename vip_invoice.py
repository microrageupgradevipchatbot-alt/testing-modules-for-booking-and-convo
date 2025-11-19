# Standard library
import logging
import os
import smtplib
import uuid
from email.mime.text import MIMEText
from pathlib import Path
from typing import Any, Dict, List, Optional

# Third-party
import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

#RAG
from langchain.tools import tool
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.messages import AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

#langgraph
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import create_react_agent



#============================================== .env  =========================================================

load_dotenv() 
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


def setup_logging():
    CURRENT_DIR = Path(__file__).parent
    LOGS_DIR = CURRENT_DIR / 'Logs'
    LOGS_DIR.mkdir(exist_ok=True)
    LOG_FILE = LOGS_DIR / 'vip_invoice.log'
    logging.basicConfig(
        filename=str(LOG_FILE),
        level=logging.INFO,
        format='%(asctime)s %(levelname)s %(name)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    logger = logging.getLogger("Upgrade-Vip")
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s', '%Y-%m-%d %H:%M:%S'))
    logger.addHandler(console_handler)
    return logger


logger = setup_logging()

if GOOGLE_API_KEY:
    logger.info("GOOGLE_API_KEY loaded successfully.")
else:
    logger.info("GOOGLE_API_KEY not found. Please set it in your environment or .env file.")

if not os.getenv("DEV_URL"):  
    logger.warning("DEV_URL not found. Please set it in your environment or .env file.")
if not os.getenv("API_KEY"):  
    logger.warning("API_KEY not found. Please set it in your environment or .env file.")  
dev_url = os.getenv("DEV_URL")
api_key = os.getenv("API_KEY")

#==========================================Flight Functions================================================================

def get_flight_details_from_api(flight_number: str, flight_date: str) -> dict:
    logger.info(f"🛫 Calling flight details API with parameters:")
    logger.info(f"   - Flight Number: {flight_number}")
    logger.info(f"   - Flight Date: {flight_date}")
    

    endpoint = f"{dev_url}get_flight_details?flight_number={flight_number}&flightdate={flight_date}"
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    try:
        logger.info(f"🌐 Calling Production endpoint: {endpoint}")
        response = requests.get(endpoint, headers=headers, timeout=10)
        response.raise_for_status()
        try:
            result = response.json()
            logger.info(f"✅ Successfully connected to flight details API (Production) : {result}")
            # Filter only required fields
            filtered_flights = []
            for flight in result.get("data", []):
                filtered_flight = {
                    "origin_iata_code": flight.get("origin_iata_code"),#"TLV",
                    "originName": flight.get("originName"),#Ben Gurion Airport TLV
                    "origin_airport": flight.get("origin_airport"),
                    "origin_time":flight.get("origin_time"),
                    "destination_iata_code": flight.get("destination_iata_code"),
                    "destinationName": flight.get("destinationName"),
                    "destination_airport": flight.get("destination_airport"),
                    "destination_time": flight.get("destination_time"),
                    "date_departure": flight.get("date_departure"),
                    "date_arrival": flight.get("date_arrival"),
                 
                }
                filtered_flights.append(filtered_flight)
            return {
                "code": result.get("code", 1),
                "message": result.get("message", "success"),
                "data": filtered_flights
            }
        except Exception as e:
            logger.error(f"❌ Invalid JSON response from Production: {e}")
            return {"error": "Invalid JSON response", "message": "API returned invalid data format"}
    except Exception as e:
        return {"error": "Request failed", "message": str(e)}  
def format_flight_choice_message_impl(flight_data: dict) -> str:
    logger.info(f"🚪 Inside Formatting flight choice message function")
    if not flight_data or "data" not in flight_data or not flight_data["data"]:
        return "Sorry, flight details could not be retrieved make sure your flight number is correct and date is in MM/DD/YYYY format like 10/29/2025."
    info = flight_data["data"][0]
    msg = (
        f"Departure:\n"
        f"{info.get('origin_iata_code', '')}   {info.get('origin_time', '')}\n"
        f"{info.get('date_departure', '')}\n"
        f"{info.get('originName', '')}\n\n"
        f"Arrival:\n"
        f"{info.get('destination_iata_code', '')}   {info.get('destination_time', '')}\n"
        f"{info.get('date_arrival', '')}\n"
        f"{info.get('destinationName', '')}\n\n"
        f"Which do you want to choose: arrival or departure?"
    )
    
    return msg

#=========================================== VIP Services Functions ================================================================

def get_vip_services(airport_id: str, travel_type: str, currency: str, service_id: str = None) -> dict:
    # Validate currency parameter
    if not currency or currency.strip() == "":
        logger.error("❌ Currency parameter is required for VIP services API")
        return {"error": "Currency not specified", "message": "Please select a currency preference first."}
    
    logger.info(f"🛎️ Calling VIP services API - airport_id={airport_id}, travel_type={travel_type}, currency={currency}")
    

    endpoint = f"{dev_url}vip_services?airport_id={airport_id}&travel_type={travel_type}&currency={currency}&service_id={service_id}"
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    try:
        logger.info(f"🌐 Calling Production endpoint: {endpoint}")
        response = requests.get(endpoint, headers=headers, timeout=8)
        response.raise_for_status()
        try:
            result = response.json()
            logger.info("✅ Successfully connected to VIP services API (Production)")
            # Filter out unnecessary fields from each service card
            filtered_services = []
            for service in result.get("data", []):
                filtered_service = {
                    "title": service.get("title"),
                    "price": service.get("price"),
                    "currency": service.get("currency"),
                    "airport_name": service.get("airport_name"),
                    "words": service.get("words"),
                    "adults_1": service.get("adults_1"),
                    "adults_2": service.get("adults_2"),
                    "adults_3": service.get("adults_3"),
                    "adults_4": service.get("adults_4"),
                    "adults_5": service.get("adults_5"),
                    "adults_6": service.get("adults_6"),
                    "adults_7": service.get("adults_7"),
                    "adults_8": service.get("adults_8"),
                    "adults_9": service.get("adults_9"),
                    "adults_10": service.get("adults_10"),
                    "refund_text": service.get("refund_text"),
                    "price_mutiple": service.get("price_mutiple"),
                    "meeting_point": service.get("meeting_point"),
                    "cancellation_policy": service.get("cancellation_policy"),
                    "supplierservicename": service.get("supplierservicename"),
                    # Add any other required fields here
                }
                filtered_services.append(filtered_service)
            return {
                "code": result.get("code", 1),
                "message": result.get("message", "success"),
                "data": filtered_services
            }
        except Exception as e:
            logger.error(f"❌ Invalid JSON response from Production: {e}")
            return "Sorry Invalid JSON response from VIP services API"
    except Exception as e:
        logger.error(f"❌ VIP services API request failed: {e}")
        return "Sorry VIP services API request failed"
def format_vip_services_message(vip_data, flight_data, travel_type, passenger_count, preferred_currency):
    logger.info(f"🚪 Inside Formatting vip_services function")
    services = vip_data.get("data", []) if vip_data else []
    if not services:
        return "Sorry, no VIP services are available for your selected flight and requirements."
    
    try:
        passenger_count_int = int(passenger_count) if passenger_count is not None else 0
        if passenger_count_int <= 0:
            return "Invalid passenger count. Please provide a valid number of adults (1-10)."
        if passenger_count_int > 10:
            return "Sorry, we cannot accommodate more than 10 adults. Please enter a number between 1 and 10."
    except (ValueError, TypeError):
        return "Invalid passenger count. Please provide a valid number of adults (1-10)."
    
    currency_symbols = {"USD": "$", "EUR": "€", "GBP": "£"}
    symbol = currency_symbols.get(preferred_currency, "$")
    
    msg = "Available VIP Services:\n\n"
    for i, service in enumerate(services, 1):
        title = service.get("title", "VIP Service")
        price_key = f"adults_{passenger_count}"
        price = service.get(price_key, service.get("price", 0))
        refund_text = service.get("refund_text", "")
        words = service.get("words", "")
        
        msg += f"{i}. Title: **{title}**\n"
        msg += f"   PRICE: {symbol}{price}\n\n"
        
        msg += "**Cancellations and modifications:**\n"
        if refund_text:
            msg += f"  {refund_text}\n\n"
        else:
            msg += "   Not specified\n\n"
        
        msg += "**Description:**\n"
        if words:
            details = [detail.strip() for detail in words.split(",")]
            for detail in details:
                if detail:
                    msg += f"  {detail}\n"
        else:
            msg += "   Not specified\n"
        
        msg += "\n" + "="*50 + "\n\n"
    logger.info(f"✈️ Formatted VIP services message: {msg}")
    msg += "Please select a service by typing the number (e.g., '1', '2', etc.)"
    return msg

#=========================================== Invoice Generation Function ================================================================
def generate_single_invoice(extracted_info):
    logger.info(f"🚪 Inside single generate invoice function {extracted_info}")
    

    interest = extracted_info.get("primary_interested", "").strip().lower()

    # --- Required fields ---
    base_required_fields = [
        "primary_flight_number", "primary_flight_date", "primary_flight_details",
        "primary_service_selected", "primary_passenger_count",
        "primary_preferred_time", "primary_msg_for_steward", "primary_email"
    ]

    if interest == "vip":
        required_fields = base_required_fields + [
            "primary_Arrival_or_departure", "primary_flight_class",
            "primary_luggage_count", "primary_get_services"
        ]
    elif interest == "transfer":
        required_fields = base_required_fields + [
            "primary_airport_transfer_details", "primary_address"
        ]
    else:
        logger.error(f"❌ Unknown primary service type '{interest}'")
        return None

    for field in required_fields:
        if not extracted_info.get(field):
            logger.error(f"❌ Missing required field '{field}' for service type '{interest}'")
            return None

    logger.info("✅ All required fields present for invoice generation")

    # --- Flight info ---
    
# ...existing code...
    flight_details = extracted_info.get("primary_flight_details", {}) or {}
    # FIX: Unwrap if nested under 'flight_details_tool_response'
    if isinstance(flight_details, dict) and "flight_details_tool_response" in flight_details:
        flight_details = flight_details["flight_details_tool_response"]
    flight_data = (flight_details.get("data") or [{}])[0]
# ...existing code...


    # --- Service list ---
    

    service_selected = extracted_info.get("primary_service_selected", "")
    services_data = []
    interest = extracted_info.get("primary_interested", "").strip().lower()
    # ...existing code...
    if interest == "vip":
        vip_data = extracted_info.get("primary_get_services", {})
        # Unwrap if nested under 'vip_services_tool_response'
        if isinstance(vip_data, dict) and "vip_services_tool_response" in vip_data:
            vip_data = vip_data["vip_services_tool_response"]
        services_data = vip_data.get("data", [])
        service_name_fallback = "Airport VIP Service"
    else:
        transfer_data = extracted_info.get("primary_airport_transfer_details", {})
        # Unwrap if nested under 'transport_services_tool_response'
        if isinstance(transfer_data, dict) and "transport_services_tool_response" in transfer_data:
            transfer_data = transfer_data["transport_services_tool_response"]
        services_data = transfer_data.get("data", [])
        service_name_fallback = "Transport Service"
    # ...existing code...

    service_name, service_words, service_refund = service_name_fallback, "", "usually 48 hours"
    selected_service = None

    if isinstance(service_selected, dict):
        selected_service = service_selected
    elif str(service_selected).strip():
        sel = str(service_selected).strip()
        if sel.isdigit():
            idx = int(sel) - 1
            if 0 <= idx < len(services_data):
                selected_service = services_data[idx]
        else:
            key = "title" if interest == "vip" else "name"
            selected_service = next(
                (s for s in services_data 
                 if s.get(key) and s.get(key, "").lower() == sel.lower()), 
                None
            )
    if selected_service:
        if interest == "vip":
            service_name = selected_service.get("title", service_name)
        else:
            service_name = selected_service.get("name", service_name)
        service_words = selected_service.get("words", "")
        service_refund = selected_service.get("refund_text", service_refund)

    # --- Travel info ---
    travel_type = extracted_info.get("primary_Arrival_or_departure", "").lower()
    if interest == "vip":
        if travel_type == "departure":
            route_display, code, time, name = (
                "Departure",
                flight_data.get("origin_iata_code", ""),
                f"{flight_data.get('origin_time', '')}",
                flight_data.get("originName", ""),
            )
        else:  # arrival by default
            route_display, code, time, name = (
                "Arrival",
                flight_data.get("destination_iata_code", ""),
                f"{flight_data.get('destination_time', '')}",
                flight_data.get("destinationName", ""),
            )
    elif interest == "transfer":
        if travel_type == "departure":
            route_display, code, time, name = (
                "Departure",
                flight_data.get("origin_iata_code", ""),
                f"{flight_data.get('origin_time', '')}",
                flight_data.get("originName", ""),
            )
        else:  # arrival by default
            route_display, code, time, name = (
                "Arrival",
                flight_data.get("destination_iata_code", ""),
                f"{flight_data.get('destination_time', '')}",
                flight_data.get("destinationName", ""),
            )
    # --- Currency + price ---
    currency = extracted_info.get("primary_preferred_currency")
    symbol = "$" if currency == "USD" else "€" if currency == "EUR" else "£"
    price = extracted_info.get("primary_price")

    logger.info(f"💰 Service price: {symbol}{price} {currency}")

    # --- Build invoice ---
    if interest == "vip":
        invoice = f"""<h2><b>BOOKING INVOICE - UpgradeVIP Services</b></h2>
<br>
<b>Flight Information:</b>
- Flight: {extracted_info.get('primary_flight_number')} on {extracted_info.get('primary_flight_date')}
- {route_display}:
  {code}
  {time}
  {name}
<br><b> Service Type:</b> {service_name}

<br><b>Service Details:</b>
- Adults: {extracted_info.get('primary_passenger_count')}
- Luggage: {extracted_info.get('primary_luggage_count')} pieces
- Meeting Time: {extracted_info.get('primary_preferred_time')}
- Special Instructions: {extracted_info.get('primary_msg_for_steward')}

<br><b>Payment Summary:</b>
- Service Price: {symbol}{price} {currency}
- Total Amount: {symbol}{price} {currency}

<br><b>Contact Information:</b>
- Email: {extracted_info.get('primary_email')}

<br><b>Description:</b>
- {service_words}

<br><b>Important Notes:</b>
- Service refund policy: {service_refund}
- Please arrive 15 minutes before scheduled meeting time
"""
    else:  # transfer

        invoice = f"""<h2><b>BOOKING INVOICE - UpgradeVIP Transport Services</b></h2>

<b>Flight Information:</b>
<br>- Flight: {extracted_info.get('primary_flight_number')} on {extracted_info.get('primary_flight_date')}
- {route_display}:
  {code}
  {time}
  {name}
<br><b> Service Type:</b> {service_name}

<br><b>Transport Details:</b>
- Adults: {extracted_info.get('primary_passenger_count')}
- Pickup/Drop-off Address: {extracted_info.get('primary_address')}
- Pickup Time: {extracted_info.get('primary_preferred_time')}
- Special Instructions: {extracted_info.get('primary_msg_for_steward')}

<br><b>Payment Summary:</b>
- Service Price: {symbol}{price} {currency}
- Total Amount: {symbol}{price} {currency}

<br><b>Contact Information:</b>
- Email: {extracted_info.get('primary_email')}

<br><b>Description:</b>
- {service_words}

"""

    logger.info("🎉 Invoice generated successfully!")
    logger.info(f"📄 Invoice preview: {invoice}...")
    return invoice

#===========================================Flight tools=========================================================


@tool
def flight_details_tool(flight_number: str, flight_date: str):
    """
    Call external API to fetch flight details.

    Parameters:
      flight_number (str): The user's flight number (e.g., 'LY001').
      flight_date (str): The user's flight date (e.g., '11/31/2025' in mm/dd/yyyy format).

    Call this tool as soon as both flight number and flight date are provided by the user.
    """
    return get_flight_details_from_api(flight_number, flight_date)
@tool
def format_flight_choice_tool(flight_data: dict) -> str:
    """Format flight details into a user-friendly message after calling flight_details_tool."""
    # Unwrap if the LLM nested it or sent a single object instead of {data:[...]}
    if isinstance(flight_data, dict) and "flight_details_tool_response" in flight_data:
        flight_data = flight_data["flight_details_tool_response"]
    # If the LLM sent a single-flight dict, wrap it as {data: [dict]}
    if isinstance(flight_data, dict) and "data" not in flight_data and "flight_no" in flight_data:
        flight_data = {"data": [flight_data]}
    return format_flight_choice_message_impl(flight_data)


#===========================================VIP Services tools=========================================================
@tool
def vip_services_tool(airport_id: str, travel_type: str, currency: str, service_id: str = None) -> dict:
    """
    Call external API to fetch available Airport VIP services based on flight details and user preferences.

    Parameters:
      airport_id (str): The airport ID from the flight details object.
        - For 'Departure', use the 'origin_airport' field from flight details (e.g., flight_details["origin_airport"]).
        - For 'Arrival', use the 'destination_airport' field from flight details (e.g., flight_details["destination_airport"]).
      travel_type (str): "Arrival" or "Departure" as selected by the user.
      currency (str): User's preferred currency (USD, EUR, GBP).
      service_id (str, optional): keep it null as we are not taking it from user.

    The agent must extract airport_id from the correct field in primary_flight_details or secondary_flight_details,
    depending on whether the user is booking a primary or secondary service, and based on the user's arrival/departure selection.
    """
    return get_vip_services(airport_id, travel_type, currency, service_id)
@tool
def format_vip_services_tool(vip_data, flight_data, travel_type, passenger_count, preferred_currency) -> str:
    """Format VIP services into a user-friendly message after calling vip_services_tool."""
    if (
        isinstance(vip_data, dict)
        and "vip_services_tool_response" in vip_data
        and isinstance(vip_data["vip_services_tool_response"], dict)
    ):
        vip_data = vip_data["vip_services_tool_response"]
    # Unwrap flight_data if needed (for consistency)
    if (
        isinstance(flight_data, dict)
        and "flight_details_tool_response" in flight_data
        and isinstance(flight_data["flight_details_tool_response"], dict)
    ):
        flight_data = flight_data["flight_details_tool_response"]

    return format_vip_services_message(vip_data, flight_data, travel_type, passenger_count, preferred_currency)

#========================================== Invoice Generation tool ===============================================================

@tool
def single_generate_invoice_tool(extracted_info: dict) -> str:
    """Generate invoice for one service selected.

    extracted_info must be a dict with keys exactly:
    primary_interested(airport vip ->"vip" , airport transfer->"transfer"), primary_flight_number, primary_flight_date, primary_flight_details,
    primary_service_selected, primary_passenger_count, primary_preferred_time,
    primary_msg_for_steward, primary_email, primary_price, primary_preferred_currency,
    primary_luggage_count, primary_flight_class, primary_Arrival_or_departure,
    primary_get_services (for VIP) OR primary_airport_transfer_details and primary_address (for Transfer).
     
    """

    logger.info(f"🔎Extracted info passed to invoice tool: {extracted_info}")
    return generate_single_invoice(extracted_info)


tools = [   flight_details_tool,
            format_flight_choice_tool,
            vip_services_tool,
            format_vip_services_tool,
            single_generate_invoice_tool
        ]

#================================================ LLM_AND_REACT_AGENT_Setup =========================================================================


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=4,
    google_api_key=GOOGLE_API_KEY,
)

memory = InMemorySaver()

#=============================================== PROMPT =======================================================================


SYSTEM_PROMPT = """
 extracted_info is a dictionary that contains all the information collected from the user during the conversation.
 "primary_interested":  "vip" or "transfer",
    "primary_flight_number": ly001 or BA111 etc,
    "primary_flight_date": ,
    "primary_flight_details": flight details object returned by flight_details_tool,
    "primary_Arrival_or_departure": arrival or departure,
    "primary_flight_class": economy/plus, business, first,
    "primary_passenger_count": integer number,
    "primary_luggage_count": integer number,
    "primary_preferred_currency": USD, EUR, GBP,
    "primary_get_services": vip services object returned by vip_services_tool,
    "primary_service_selected": service name or number selected by user,
    "primary_price": price of selected service,
    "primary_preferred_time": ,
    "primary_msg_for_steward": ,
    "primary_email": ,
    "primary_address": ,
    "primary_confirmation": 



 when user give flight number and date call flight_details_tool(flight_number: str, flight_date: str)
 flight_data = flight_details_tool response
 then call format_flight_choice_tool(flight_data: dict) with  flight_data
 
 when user selects arrival or departure 
  if arrival is travel_type then airport_id = flight_data["destination_airport"]
 if departure is travel type then airport_id = flight_data["origin_airport"]

  ask for currency preference (USD,EUR,GBP) store as currency and number of adults (1-10) store as passenger_count
  now ask no.of luggage pieces (1-10) store as primary_luggage_count 
 then call vip_services_tool(airport_id: str, travel_type: str, currency: str, service_id: str = None) 
 with airport_id , travel_type = primary_Arrival_or_departure , currency (USD,EUR,GBP), service_id = None.
 
 then immediately call format_vip_services_tool(vip_data, flight_data, travel_type, passenger_count, preferred_currency)
 with vip_data = vip_services_tool response , flight_data = flight_details_tool response.

ask user select service by name or number store as primary_service_selected 
and then ask flight class(economy/plus, business, first) 
then ask for preferred meeting time , message for steward , email id .

then immediately call single_generate_invoice_tool(extracted_info: dict) passing full extracted_info containing all the above details collected from user.
 

"""

agent = create_react_agent(
    llm,
    tools=tools,
    checkpointer=memory,  # save convo in RAM
    prompt=SYSTEM_PROMPT,
  #  pre_model_hook=trim_messages,  # run trimming before each model call     
)

#========================================= Main for local testing ============================================================
import asyncio

async def main():
    print("UpgradeVIP Flight Bot (type 'exit' to quit)")
    session_id = str(uuid.uuid4())
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        messages_to_send = [{"role": "user", "content": user_input}]
        logger.info(f"📥 Messages sending to llm: {messages_to_send}")

        try:
            result = await agent.ainvoke(
                {"messages": messages_to_send},
                config={
                    "configurable": {"thread_id": session_id},
                    "max_iterations": 5
                }
            )
            logger.info(f"🔄 Agent response: {result}")

            messages = result.get("messages", [])
            bot_reply = None
            for m in reversed(messages):
                if isinstance(m, AIMessage):
                    bot_reply = getattr(m, "content", None)
                    break
            logger.info(f"\n\n🤖 Bot({session_id}): {bot_reply}")
             # Fix: Extract text if bot_reply is a list of dicts
            if isinstance(bot_reply, list) and bot_reply and isinstance(bot_reply[0], dict) and "text" in bot_reply[0]:
                print(f"🤖 Bot: {bot_reply[0]['text']}")
            else:
                print(f"🤖 Bot: {bot_reply}")

        except Exception as e:
            logger.error(f"❌ Error during agent invocation: {e}")
            print("🤖 Bot: Sorry, something went wrong. Please try again later.")

if __name__ == "__main__":
    asyncio.run(main())
