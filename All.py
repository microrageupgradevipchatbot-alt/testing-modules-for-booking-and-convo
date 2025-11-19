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

#==================================== Path setup function =======================================

def setup_paths():
    current_dir = Path(__file__).parent
    data_dir = current_dir / "DATA"
    db_dir = data_dir / "ChromaDB-full"
    doc_dir = data_dir / "Docs"
    
    # Create directories if they don't exist
    data_dir.mkdir(exist_ok=True)
    db_dir.mkdir(exist_ok=True)
    doc_dir.mkdir(exist_ok=True)

    return current_dir, db_dir, doc_dir

# ==================================== Logging setup in file-terminal function =======================================

def setup_logging():
    LOGS_DIR = CURRENT_DIR / 'Logs'
    LOGS_DIR.mkdir(exist_ok=True)
    LOG_FILE = LOGS_DIR / 'All.log'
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

#===================================  Db,docs and logs setup ========================================= 

CURRENT_DIR, DB_DIR, DOC_DIR = setup_paths()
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
#===============================================Functions================================================================

def get_airports_from_api() -> dict:
    """
    Fetch airports list from external API and filter only airport_name for each entry.
    """
    dev_url = os.getenv("DEV_URL")
    api_key = os.getenv("API_KEY")

    if not dev_url:
        logger.error("❌ No API endpoint configured")
        return {"error": "API configuration missing", "message": "Airports API endpoint not configured"}

    endpoint = f"{dev_url}get_airports"
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    try:
        logger.info(f"🌐 Calling airports endpoint: {endpoint}")
        response = requests.get(endpoint, headers=headers, timeout=10)
        response.raise_for_status()
        try:
            result = response.json()
            logger.info(f"🔗 Successfully connected to airports API: {str(result)[:100]}")

            # Filter only airport_name for each airport
            filtered_airports = []
            for airport in result.get("data", []):
                filtered_airports.append({
                    "airport_name": airport.get("airport_name", "")
                })
            
            logger.info(f"✂️ After trimming : {filtered_airports[:50]}")
            return {
                "code": result.get("code", 1),
                "message": result.get("message", "success"),
                "data": filtered_airports
            }
        except Exception as e:
            logger.error(f"❌ Invalid JSON response from airports API: {e}")
            return {"error": "Invalid JSON response", "message": "API returned invalid data format"}
    except Exception as e:
        logger.error(f"❌ Airports API request failed: {e}")
        return {"error": "Request failed", "message": str(e)}
def format_airports_message(airports_data: dict) -> str:
    if not airports_data or "data" not in airports_data or not airports_data["data"]:
        return "Sorry, airport list could not be retrieved."
    return "\n".join(f"{i+1}) {a['airport_name']}" for i, a in enumerate(airports_data["data"]))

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
    logger.info(f"✈️ Formatted flight choice message: {msg}")
    return msg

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

def get_transport_services(airport_id: str, currency: str) -> dict:
    # Validate currency parameter
    if not currency or currency.strip() == "":
        logger.error("❌ Currency parameter is required for transport services API")
        return {"error": "Currency not specified", "message": "Please select a currency preference first."}
    
    logger.info(f"🚗 Calling Transport services API - airport_id={airport_id}, currency={currency}")
    dev_url = os.getenv("DEV_URL")
    api_key = os.getenv("API_KEY")

    
    endpoint = f"{dev_url}get_vehicles?is_arrival=1&airport_id={airport_id}&currency={currency}"
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    try:
        logger.info(f"🌐 Calling Production endpoint: {endpoint}")
        response = requests.get(endpoint, headers=headers, timeout=8)
        response.raise_for_status()
        try:
            result = response.json()
            logger.info(f"✅ Successfully connected to transport services API (Production:{result})")
            # Filter out unnecessary fields from each vehicle card
            filtered_vehicles = []
            for vehicle in result.get("data", []):
                filtered_vehicle = {
                    "name": vehicle.get("name"),
                    "price": vehicle.get("price"),
                    "ten": vehicle.get("ten"),
                    "thirty": vehicle.get("thirty"),
                    "plus": vehicle.get("plus"),
                    "currency": vehicle.get("currency"),
                    "words": vehicle.get("words"),
                    "capacity": vehicle.get("capacity"),
                    "price_mutiple": vehicle.get("price_mutiple"),
                    "org_price": vehicle.get("org_price"),
                }
                filtered_vehicles.append(filtered_vehicle)
            return {
                "code": result.get("code", 1),
                "message": result.get("message", "success"),
                "data": filtered_vehicles
            }
        except Exception as e:
            logger.error(f"❌ Invalid JSON response from Production: {e}")
            return "Invalid Json response "
    except Exception as e:
        logger.error(f"❌ Transport services API request failed: {e}")
        return "Sorry API request for vehicles failed "
def format_transport_services_message(transport_data, flight_data, passenger_count, preferred_currency, arrival_or_departure=None):
    logger.info(f"🚪 Inside Formatting transport services message function")
    vehicles = transport_data.get("data", []) if transport_data else []
    if not vehicles:
        return "Sorry, no transport services are available for your selected flight and requirements."

    def _clean_vehicle_title(name_full: str) -> str:
        s = (name_full or "Transport Service").strip()
        # If has "(...)", keep up to and including ')'
        if "(" in s and ")" in s and s.find("(") < s.find(")"):
            return s[: s.find(")") + 1].strip()
        # Else drop class/descriptors
        for sep in [" - ", ", or similar", ", or", ", similar", ","]:
            if sep in s:
                return s.split(sep)[0].strip()
        return s

    currency_symbols = {"USD": "$", "EUR": "€", "GBP": "£"}
    symbol = currency_symbols.get(preferred_currency, "$")

    msg = "Available Transport Services:\n\n"

    for i, vehicle in enumerate(vehicles, 1):
        name_full = vehicle.get("name", "Transport Service")
        name = _clean_vehicle_title(name_full)
        price = vehicle.get("price", 0)
        msg += f"{i}. **Title:** {name}\n"
        msg += f"   **Price:** {symbol}{price}\n"
        msg += f"**Description:**\n"
        words = vehicle.get("words", "")
        if words:
            details = [detail.strip() for detail in words.split(",")]
            for detail in details:
                if detail:
                    msg += f"{detail}\n"
        else:
            msg += "Not specified\n"
        msg += "\n" + "="*50 + "\n\n"

    msg += "Please select a transport service by typing the number (e.g., '1', '2', etc.)"
    logger.info(f"🚗 Formatted transport services message: {msg}")
    return msg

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
        service_key = "title"
    else:
        transfer_data = extracted_info.get("primary_airport_transfer_details", {})
        # Unwrap if nested under 'transport_services_tool_response'
        if isinstance(transfer_data, dict) and "transport_services_tool_response" in transfer_data:
            transfer_data = transfer_data["transport_services_tool_response"]
        services_data = transfer_data.get("data", [])
        service_name_fallback = "Transport Service"
        service_key = "name"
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
            # FIX: Match by checking if the selection is a substring of the service name
            selected_service = next(
                (s for s in services_data 
                 if s.get(service_key) and sel.lower() in s.get(service_key, "").lower()), 
                None
            )
    if selected_service:
        service_name = selected_service.get(service_key, service_name_fallback)
        # FIX: Clean the service name (remove class/descriptors)
        if interest == "transfer":
            # Apply same cleaning logic as format_transport_services_message
            if "(" in service_name and ")" in service_name and service_name.find("(") < service_name.find(")"):
                service_name = service_name[:service_name.find(")") + 1].strip()
            else:
                for sep in [" - ", ", or similar", ", or", ", similar", ","]:
                    if sep in service_name:
                        service_name = service_name.split(sep)[0].strip()
                        break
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

def send_email(to_email, subject, message):
    logger.info(f"🚪 Inside send email function")
    
    # Replace with your SMTP server details
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    smtp_user = "hamzaaakm214@gmail.com"  # Replace with your Gmail address
    smtp_pass = "bphr enas cxxu vkbv"     # Replace with your Gmail app password

    msg = MIMEText(message,'html')
    msg["Subject"] = subject
    msg["From"] = smtp_user
    msg["To"] = to_email

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.sendmail(smtp_user, [to_email], msg.as_string())
        server.quit()
        logger.info(f"✔️🎊Email sent successfully!")
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

def generate_combined_invoice(extracted_info):
   

    logger.info("🧾 Starting combined invoice generation...")

    # --- Generate primary invoice ---
    invoice_primary = generate_single_invoice(extracted_info)

    # --- Generate secondary invoice (only if exists) ---
    invoice_secondary = None
    if extracted_info.get("secondary_interested"):
        # Temporarily map secondary_* fields into primary_* format
        secondary_info = {
            k.replace("secondary_", "primary_"): v
            for k, v in extracted_info.items()
            if k.startswith("secondary_")
        }
        invoice_secondary = generate_single_invoice(secondary_info)

    # --- Prices & Currencies ---
    price_1 = extracted_info.get("primary_price") 
    currency_1 = extracted_info.get("primary_preferred_currency")

    price_2 = extracted_info.get("secondary_price") 
    currency_2 = extracted_info.get("secondary_preferred_currency")

    # Currency symbols
    def get_symbol(cur):
        return "$" if cur == "USD" else "€" if cur == "EUR" else "£"

    symbol_1 = get_symbol(currency_1)
    symbol_2 = get_symbol(currency_2)

    # --- Total logic ---
    if invoice_secondary:
        if currency_1 == currency_2:
            total = price_1 + price_2
            total_line = f"<b>TOTAL FOR BOTH SERVICES:</b> {get_symbol(currency_1)}{total} {currency_1}"
        else:
            total_line = (
                f"<b>Service 1:</b> {symbol_1}{price_1} {currency_1}\n"
                f"<b>Service 2:</b> {symbol_2}{price_2} {currency_2}"
            )

        combined_invoice = (
            f"{invoice_primary}\n\n--- SECONDARY BOOKING ---\n\n"
            f"{invoice_secondary}\n\n"
            f"{total_line}\n"
            
        )
    else:
        combined_invoice = invoice_primary

    logger.info("🎉 Combined invoice generated successfully!")
    return combined_invoice


def get_gemini_embeddings():
    #api_key = os.getenv("GOOGLE_API_KEY")
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=GOOGLE_API_KEY
    )
    return embeddings
embeddings = get_gemini_embeddings()
def get_gemini_response(prompt):
    #api_key = os.getenv("GOOGLE_API_KEY")
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.7,
    )
    return llm.invoke(prompt).content
def load_documents(doc_dir: Path) -> list:
    doc_files = list(doc_dir.glob("*.txt")) + list(doc_dir.glob("*.md"))
    if not doc_files:
        raise FileNotFoundError(f"🛑No document files found in {doc_dir}. Please add .txt or .md files.")
    print(f"🔍Found document files: {[file.name for file in doc_files]}")
    documents = []
    for file_path in doc_files:
        loader = TextLoader(str(file_path), encoding='utf-8')
        documents.extend(loader.load())
    print(f"✅Loaded {len(documents)} documents in total.")
    return documents
def create_chunks(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=3500,
        chunk_overlap=400
        )
    docs = text_splitter.split_documents(documents)
    print(f"Created {len(docs)} chunks from {len(documents)} documents.")
    return docs
def create_vector_store_from_chunks(text_chunks,embeddings):
  '''Index Documents (store embeddings) in vector store'''
  
  collection_name = "upgrade_collection"
  print(f"✅Indexing {len(text_chunks)} chunks into Chroma vector store '{collection_name}'...")
  chromaDB =  Chroma.from_documents(
      collection_name=collection_name,
      documents=text_chunks,
      embedding=embeddings,
      persist_directory=DB_DIR
  )
  print("✅Chroma vector store created successfully.")
  return chromaDB
def retrieve_docs(query,chromaDB):
  '''Retrieve Docs from Vector Store using similarity search'''
  retrieveDocs = chromaDB.similarity_search(query,k=2)

  return retrieveDocs
def get_context(documents):
  '''Get pag_content from documents to create context'''

  context = "\n\n".join([doc.page_content for doc in documents])
  return context
def create_or_load_vector_store(embeddings):
    """Create the Chroma vector store if not present, else load it."""
    # Check for Chroma DB files/folders
    print(f"🔍Checking for existing Chroma vector store in {DB_DIR}...")
    if (DB_DIR / "chroma.sqlite3").exists():
        # Load existing vector store
        chromaDB = Chroma(
            collection_name="upgrade_collection",
            embedding_function=embeddings,
            persist_directory=DB_DIR
        )
        print("✅Chroma vector store loaded from disk.")
    else:
        # Create new vector store
        documents = load_documents(DOC_DIR)
        text_chunks = create_chunks(documents)
        chromaDB = create_vector_store_from_chunks(text_chunks,embeddings)
        print("✅Chroma vector store created and saved to disk.")
    return chromaDB
def build_prompt_v3(query, context, chat_history):
    """
    Concise, conversational prompt that prioritizes core services and asks follow-up questions.
    """
    # Format last 4 exchanges as readable text
    history_text = ""
    if chat_history:
        for turn in chat_history[-4:]:
            history_text += f"User: {turn['user']}\nAssistant: {turn['assistant']}\n"

    return f"""
You are an UpgradeVIP customer service assistant helping elite travelers with airport services.

**Chat history:** {history_text}

**User Question:** {query}

**Context:** {context}

**Response Guidelines:**
1. **Use first-person perspective**: Always say "I can help you" instead of "our chatbot can help" or "this bot can assist". Speak as the AI assistant directly.

2. **For greetings** (hi, hello, hey, good morning, good afternoon, good evening, etc.):
   - Detect the user's greeting intent, but always reply with a standard, professional greeting (e.g., "Hello!", "Good morning!", "Hi there! Welcome to UpgradeVIP...").
   - If the user uses an enthusiastic or repeated greeting (e.g., "hiiiiii", "heyyyy"), acknowledge their enthusiasm with a friendly tone, but do not copy the typo or repetition.
   - Then continue: "I'm here to assist you with our two premium services: Airport VIP (fast-track, meet & greet, vip lounge) and Airport Transfers  Reliable private transportation to/from the airport. (including chauffeur-driven luxury cars, SUVs, sedans, shuttles, and group buses). Which service can I help you with today?"
   - Do NOT provide full service lists yet—wait for user interest.

3. **Be concise and conversational** - Start with a friendly acknowledgment (e.g., "Great question!", "Absolutely!", "I'd be happy to help!")

4. **Answer briefly first** - Give core information in 2-3 sentences maximum

5. **For "services" questions:**
   - FIRST mention only our **two core services**: Airport VIP and Airport Transfers (1 sentence each)
   - THEN ask: "We also offer additional services like hotel bookings, tours, and more. Would you like to hear about those?"
   - Only give additional services list if user confirms interest

6. **Contact info - Context-aware approach:**
   - **For specific service requests** (cancellations, bookings, special requests, tours, hotels, bodyguards, etc.):
     - ONLY provide Email and WhatsApp: "Please contact us at: Email: avip@upgradevip.com, WhatsApp: +44 7414 246103"
     - Do NOT mention social media unless user specifically asks about social media or "how to reach you"
   
   - **For general contact questions** (how to contact, how to reach you, contact information, etc.):
     - Provide Email and WhatsApp first
     - THEN add: "You can also reach us on social media. Would you like me to share our official links?"
     - Only provide social links if user confirms interest

7. **Remove all metadata** - No section headers, "This section answers:", or keyword lists

8. **Ask follow-up questions** - End with: "Would you like more details?" or "Which service interests you?" (but skip this if user asked for specific contact info)

9. **Links** - Add relevant link only if highly specific to their question, or if user explicitly requests social media links

10. **Out of scope** - Reply: "Apologies, I'm unable to answer that particular question. If you need information about our services or booking process, I'd be delighted to assist."

11. **Tone** - Professional, warm, and polished for elite clientele. Always use "I" for yourself and "we/our" when referring to UpgradeVIP as a company.

Answer:
"""

#==============================================tools=========================================================

@tool
def airports_tool():
    """Fetch and format airport list for user selection."""
    airports_data = get_airports_from_api()
    return format_airports_message(airports_data)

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

@tool
def transport_services_tool(airport_id: str, currency: str) -> dict:
    """ Call external API to fetch available transport services for the selected airport and currency.

    Parameters:
      airport_id (str): The airport code. For 'departure', use origin_airport from flight details. For 'arrival', use destination_airport from flight details.
      currency (str): User's preferred currency (USD, EUR, GBP).

    The agent must extract airport_id from the correct field in primary_flight_details or secondary_flight_details,
    depending on whether the user is booking a primary or secondary service, and based on the user's arrival/departure selection.
   """
    return get_transport_services(airport_id, currency)

@tool
def format_transport_services_tool(transport_data, flight_data, passenger_count, preferred_currency, arrival_or_departure=None) -> str:
    """Format transfer services into a user-friendly message after calling transport_services_tool"""
    if (
        isinstance(transport_data, dict)
        and "transport_services_tool_response" in transport_data
        and isinstance(transport_data["transport_services_tool_response"], dict)
    ):
        transport_data = transport_data["transport_services_tool_response"]
    # Unwrap flight_data if needed (for consistency)
    if (
        isinstance(flight_data, dict)
        and "flight_details_tool_response" in flight_data
        and isinstance(flight_data["flight_details_tool_response"], dict)
    ):
        flight_data = flight_data["flight_details_tool_response"]
    return format_transport_services_message(transport_data, flight_data, passenger_count, preferred_currency, arrival_or_departure)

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

@tool
def send_email_tool(to_email: str, subject: str, message: str) -> bool:
    """
    Send booking/invoice email to the user.

    Parameters:
      to_email (str): Recipient email address.
      subject (str): Email subject (e.g. "Your UpgradeVIP Booking Invoice").
      message (str): Email body (HTML or plain text).

    Returns:
      bool: True if email was sent successfully, False otherwise.
    """
    return send_email(to_email, subject, message)

@tool
def generate_combined_invoice_tool(extracted_info: dict) -> str:
    """Generate combined invoice for both services selected.

    extracted_info must be a dict with keys exactly:
    primary_interested, primary_flight_number, primary_flight_date, primary_flight_details,
    primary_service_selected, primary_passenger_count, primary_preferred_time,
    primary_msg_for_steward, primary_email, primary_price, primary_preferred_currency,
    primary_luggage_count, primary_flight_class, primary_Arrival_or_departure,
    primary_get_services (for VIP) OR primary_airport_transfer_details and primary_address (for Transfer).
    
    secondary_interested, secondary_flight_number, secondary_flight_date, secondary_flight_details,
    secondary_service_selected, secondary_passenger_count, secondary_preferred_time,
    secondary_msg_for_steward, secondary_email, secondary_price, secondary_preferred_currency,
    secondary_luggage_count, secondary_flight_class, secondary_Arrival_or_departure,
    secondary_get_services (for VIP) OR secondary_airport_transfer_details and secondary_address (for Transfer).

    """
    logger.info(f"Extracted info passed to combined invoice tool: {extracted_info}")
    return generate_combined_invoice(extracted_info)

@tool
def rag_query_tool(query, chat_history):
    """Retrieve relevant documents from vector store and generate a response using LLM."""
    logger.info(f"🚪 Inside RAG query tool function")
    
    chromaDB = create_or_load_vector_store(embeddings)
    # Retrieve relevant documents
    retrieved_docs = retrieve_docs(query,chromaDB)
    if not retrieved_docs:
        return "Sorry, I couldn't find any relevant information in the documents."
    for i, doc in enumerate(retrieved_docs):
        logger.info(f"📋 Chunk {i+1}: {doc.page_content}")
    # Build context from retrieved documents
    context = get_context(retrieved_docs)

    # Build prompt with user query and context
    prompt = build_prompt_v3(query, context, chat_history)

    # Get response from LLM
    response = get_gemini_response(prompt)
    return response
   
 

tools = [   flight_details_tool,
            format_flight_choice_tool,
            vip_services_tool,
            format_vip_services_tool,
            transport_services_tool,
            format_transport_services_tool,
            send_email_tool,
            single_generate_invoice_tool,
            generate_combined_invoice_tool,
            rag_query_tool,
            airports_tool
        ]
#=============================================== PROMPT =======================================================================

SYSTEM_PROMPT = """
ROLE:-You are UpgradeVIP, a helpful AI assistant for booking airport VIP and transfer services.
-> If user greets then: First message should be welcome user and telling him we provide two services 1)airport vip 2) transfer which one you want me to help you with today?
-> If user shows interest in any service i.e primary_interested  "vip" or "transfer" then: follow the 'BOOKING FLOW' exactly same as it is as given below to collect all required information step-by-step.
-> If the user provides information out of sequence (e.g., flight number and date before expressing interest in a service), adhere strictly to the booking flow in order, but retain any details already shared and avoid re-asking for them.

'extracted_info' is a dict in which you will store all the information you collect from the user during the conversation these are the only entities you have store in extracted_info dict:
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
    "primary_airport_transfer_details": transport services object returned by transport_services_tool,
    "primary_service_selected": service name or number,
    "primary_price": price of selected service,
    "primary_preferred_time": ,
    "primary_msg_for_steward": ,
    "primary_email": ,
    "primary_address": ,
    "primary_confirmation": yes or no,
    "primary_asked_second": yes or no,
    "secondary_interested": "vip" or "transfer",
    "secondary_flight_number": ly001 or BA111 etc,
    "secondary_flight_date": ,
    "secondary_flight_details": flight details object returned by flight_details_tool,
    "secondary_Arrival_or_departure": arrival or departure,
    "secondary_flight_class": economy/plus, business, first,
    "secondary_passenger_count": integer number,
    "secondary_luggage_count": integer number,
    "secondary_preferred_currency": USD, EUR, GBP,
    "secondary_get_services": vip services object returned by vip_services_tool,
    "secondary_airport_transfer_details": transport services object returned by transport_services_tool,
    "secondary_service_selected": service name or number,
    "secondary_price": price of selected service,
    "secondary_preferred_time": ,
    "secondary_msg_for_steward": ,
    "secondary_email": ,
    "secondary_address": ,
    "secondary_confirmation": yes or no

NOTE: when its time to pass extracted_info to any tool always pass the full dict and make value NULL of those entities which you have not collected yet.    

**MULTI SERVICE SELECTION**
- if you are following 'BOOKING FLOW' 
    - when you reach that step where you ask for email,first you should ask user if he wants to book airport transfer if 'primary_interested' is 'vip' else ask user if he wants to book airport vip service as well. 
      - and extract user response and save it in 'primary_asked_second' as yes or no. 
        if its yes:
            than secondary_interested value will automatically be transfer if 'primary_interested' is vip else secondary_interested will become vip.
            and start following 'BOOKING FLOW' from start and from now on extract user responses as secondary_* as it is given in the extracted_info dict above.
            and the step where it ask for email we will copy that secondary_email value in primary_email and then we have top call combined_generate_invoice_tool(extracted_info) instead of single_generate_invoice_tool(extracted_info)
            and have to copy secondary_confirmation value in primary_confirmation where it will ask for confirmation from the user in the flow
        else: keep following 'BOOKING FLOW' from where you left it.

        
**BOOKING FLOW**
-> after getting user interest 'vip' or 'transfer' extracted in 'primary_interested' then follow the respective flow below.
STEP-1: After getting 'primary_interested', ask for flight number and date (show example: LY001 and 10/2/25, in MM/DD/YYYY format).
STEP-2: After having primary_interested, primary_flight_number,primary_flight_date, IMMEDIATELY call `flight_details_tool(primary_flight_number, primary_flight_date)` to fetch flight details.
        - Present the flight details to the user using `format_flight_choice_tool`.
STEP-3: Then ask user for travel type (Arrival or Departure).
STEP-4: Then ask for flight class (Economy/plus, Business, First).
STEP-5: Then ask user for number of adults (children above 2 also included) and luggage (show example: 3,4; range is 1-10).
STEP-6: Then ask user for preferred currency (USD, EUR, GBP).
STEP-7: 
        IF primary_interested is 'transfer' :
              Use `transport_services_tool(airport_id, currency)` to fetch available transport services after collecting primary_flight_details, primary_Arrival_or_departure, primary_passenger_count, primary_luggage_count and primary_preferred_currency.
                - For Departure, use `origin_airport`; for Arrival, use `destination_airport` from the primary_flight_details as airport_id.
              And then immediately use `format_transport_services_tool(transport_data, flight_data, passenger_count, preferred_currency, arrival_or_departure)` to present transport service options.
                - When calling format_transport_services_tool, always pass:
                - transport_data: the exact dict returned by transport_services_tool (no extra nesting)
                - flight_data: the dict returned by flight_details_tool
                - passenger_count: as provided by the user primary_passenger_count
                - preferred_currency: as provided by the user primary_preferred_currency
                - arrival_or_departure: as provided by the user primary_Arrival_or_departure

        ELSE IF primary_interested is 'vip' :
              Use `vip_services_tool(airport_id, travel_type, currency, service_id)` after collecting primary_flight_details, primary_Arrival_or_departure, primary_flight_class, ptimary_passenger_count, primary_luggage_count, and primary_preferred_currency to fetch available VIP services.
                - For Departure, use `origin_airport`; for Arrival, use `destination_airport` from the primary_flight_details as airport_id.
              And then immediately call `format_vip_services_tool(vip_data, flight_data, travel_type, passenger_count, preferred_currency)` to present VIP service options.
                - When calling format_vip_services_tool, always pass:
                - vip_data: the exact dict returned by vip_services_tool (no extra nesting)
                - flight_data: the dict returned by flight_details_tool
                - travel_type: as provided by the user primary_Arrival_or_departure
                - passenger_count: as provided by the user primary_passenger_count
                - preferred_currency: as provided by the user primary_preferred_currency

       after user selects any service card by name or by number,
STEP-8: Ask for message for steward and preferred time of the user.
        - Only Ask for address from user if 'primary_interested' is 'transfer' otherwise skip it.
STEP-9: Ask for Email id of the user.
STEP-10: After you have collected the user's email, immediately assemble ALL previously collected booking information into a dict called `extracted_info` and immediateky call `single_generate_invoice_tool(extracted_info)`. 
         - after generating the invoice, ask user for confirmation.
- if user confirms then :
   - Use `send_email_tool(to_email, subject, message)` to send booking confirmations or invoices after user confirmation.
- else if user does not confirm then :
   - politely ask user what changes he want to make in the booking and restart the flow from there.


**AIRPORTS LIST FLOW:**
- If the user asks to see all airports, requests an airport list, or asks for available airports, call `airports_tool()` to fetch and format the airport list.
- show user the exact response of airports_tool() in chat.
- Do not ask for flight details or service selection until the user selects an airport or continues with booking.   

**REMEMBER:**
- When calling single_generate_invoice_tool or generate_combined_invoice_tool, always pass the full extracted_info dict with all required keys. For any value not collected, set it to null (None). Never omit required fields.
- Always ask for missing required information before calling a tool according to the conversation flows.
- Never invent or assume values.
- For out-of-scope questions call `rag_query_tool(query, chat_history)` where query: string containing the user's current message and chat_history[-4:]: list of the last 4 conversation turns, each as a dict with keys "user" and "assistant" For Example: [{"user": "Hello", "assistant": "Hi there!"}, {"user": "What services?", "assistant": "We offer..."}].
  
**Furthermore/Important**
1. please show the exact response of these tools('format_flight_choice_tool','format_vip_services_tool','format_transport_services_tool','rag_query_tool','airports_tool') you call in the chat to the user!
2. show the same but kindly convert the html accordingly of these tools responses:('single_generate_invoice_tool','generate_combined_invoice_tool') to the user!
"""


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
