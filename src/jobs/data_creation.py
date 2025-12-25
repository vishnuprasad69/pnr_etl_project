import csv
import os
from datetime import datetime

os.makedirs('data/raw', exist_ok=True)

def generate_full_pax_csv():
    file_path = 'data/raw/pax_name.csv'
    # These are all 72 columns from your PAX DDL
    header = [
        "extract_date", "pnr_record_locator", "pnr_creation_date", "envelope_number", "pax_tattoo",
        "last_name", "last_name_key", "traveler_information_quantity", "staff_type", "first_name",
        "first_name_key", "extra_seat_flag", "cabin_baggage_flag", "pax_type", "identification_code_freetext",
        "infant_seat_indicator", "infant_first_name", "infant_first_name_key", "units_qualifier",
        "traveler_information_quantity_2", "pax_type_1", "pax_type_2", "unique_customer_id",
        "infant_seat_indicator_2", "traveler_identification_code", "pax_gender_type", "pax_age",
        "native_reference_name_flag", "native_displayed_name_flag", "native_romanization_method",
        "native_last_name", "native_last_name_key", "native_first_name", "native_first_name_key",
        "native_title", "non_native_reference_name_flag", "non_native_displayed_name_flag",
        "non_native_romanization_method", "non_native_last_name", "non_native_last_name_key",
        "non_native_first_name", "non_native_first_name_key", "non_native_title",
        "romanized_reference_name_flag", "romanized_displayed_name_flag", "romanized_romanization_method",
        "romanized_last_name", "romanized_last_name_key", "romanized_first_name", "romanized_first_name_key",
        "romanized_title", "romanized_extended_ascii_reference_name_flag", "romanized_extended_ascii_displayed_name_flag",
        "romanized_extended_ascii_romanization_method", "romanized_extended_ascii_last_name",
        "romanized_extended_ascii_last_name_key", "romanized_extended_ascii_first_name",
        "romanized_extended_ascii_first_name_key", "romanized_extended_ascii_title",
        "universal_reference_name_flag", "universal_displayed_name_flag", "universal_romanization_method",
        "universal_last_name", "universal_last_name_key", "universal_first_name", "universal_first_name_key",
        "universal_title", "pax_birth_date", "jst_create_datetime", "jst_update_datetime",
        "update_container_id", "update_user_id"
    ]

    # Helper to create a row with default values for all 72 columns
    def create_row(ext_dt, pnr, cre_dt, env, tattoo, last, first, p_type):
        row = ["0"] * len(header) # Initialize with '0'
        row[0], row[1], row[2], row[3], row[4] = ext_dt, pnr, cre_dt, env, tattoo
        row[5], row[9], row[13] = last, first, p_type
        row[11], row[12], row[27], row[28], row[35], row[36] = "N", "N", "N", "N", "N", "N" # Flags
        row[68] = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # jst_create
        row[69] = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # jst_update
        return row

    data = [
        create_row("20231027", "ANA777", "20231025", 1, "1", "SUZUKI", "ICHIRO", "ADT"),
        create_row("20231027", "ANA777", "20231025", 1, "2", "SUZUKI", "HANAKO", "ADT")
    ]

    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)
    print(f"Full PAX CSV generated with {len(header)} columns.")


def generate_full_header_csv():
    file_path = 'data/raw/pnr_header.csv'
    
    # All 95 columns from your DDL in order
    header_cols = [
        "extract_date", "pnr_record_locator", "pnr_creation_date", "envelope_number",
        "amadeus_purge_date", "utc_altea_datetime", "altea_company_code", "altea_record_locator",
        "oa_company_code", "oa_record_locator", "booking_originator_company_code", 
        "booking_originator_record_locator", "migration_company_code", "migration_record_locator",
        "reservation_numeric_company_code", "reservation_numeric_record_locator", "agent_id",
        "responsible_office_id", "responsible_office_iata_code", "queueing_office_id",
        "oa_city_code", "pseudo_city_code", "creation_office_id", "creation_agent_sign_code",
        "creator_iata_code", "utc_pnr_creation_datetime", "pos_booking_originator_office_id",
        "pax_count", "credit_line_originating_office_id", "credit_line_originating_iata_code",
        "credit_line_originating_agent_code", "credit_line_creating_office_id",
        "credit_line_creating_iata_code", "credit_line_creating_agent_code",
        "credit_line_received_from_freetext", "pos_information_freetext", "trip_choice_code",
        "standby_staff_pnr_flag", "staff_pnr_booking_able_flag", "federal_air_marshal_flag",
        "hybrid_pnr_flag", "amadeus_inventory_direct_link_pnr_flag", "codeshare_pnr_flag",
        "non_commercial_pnr_flag", "group_pnr_flag", "oa_pnr_flag", "prepaid_ticket_advice_pnr_flag",
        "corporate_pnr_flag", "dormant_pnr_flag", "third_party_tty_migration_flag",
        "domestic_pnr_flag", "international_pnr_flag", "group_tattoo", "group_name",
        "group_unassigned_pax_count", "group_native_reference_name_flag", "group_native_displayed_name_flag",
        "group_native_romanization_method", "group_non_native_reference_name_flag",
        "group_non_native_displayed_name_flag", "group_non_native_romanization_method",
        "group_romanized_reference_name_flag", "group_romanized_displayed_name_flag",
        "group_romanized_romanization_method", "group_romanized_extended_ascii_reference_name_flag",
        "group_romanized_extended_ascii_displayed_name_flag", "group_romanized_extended_ascii_romanization_method",
        "group_universal_reference_name_flag", "group_universal_displayed_name_flag",
        "group_universal_romanization_method", "non_commercial_tattoo", "non_commercial_name",
        "non_commercial_name_key", "non_commercial_unassigned_pax_count",
        "non_commercial_native_reference_name_flag", "non_commercial_native_displayed_name_flag",
        "non_commercial_native_romanization_method", "non_commercial_non_native_reference_name_flag",
        "non_commercial_non_native_displayed_name_flag", "non_commercial_non_native_romanization_method",
        "non_commercial_romanized_reference_name_flag", "non_commercial_romanized_displayed_name_flag",
        "non_commercial_romanized_romanization_method", "non_commercial_romanized_extended_ascii_reference_name_flag",
        "non_commercial_romanized_extended_ascii_displayed_name_flag", "non_commercial_romanized_extended_ascii_romanization_method",
        "non_commercial_universal_reference_name_flag", "non_commercial_universal_displayed_name_flag",
        "non_commercial_universal_romanization_method", "creator_office_id_freetext",
        "updater_office_id_freetext", "owner_office_id_freetext", "jst_create_datetime",
        "jst_update_datetime", "update_container_id", "update_user_id"
    ]

    def create_header_row(pnr, env, pax_cnt, dom_flag):
        # Default all columns to "N/A" or "0"
        row = ["0"] * len(header_cols)
        
        # Mapping key ANA data points
        row[0] = "20231027"       # extract_date
        row[1] = pnr              # pnr_record_locator
        row[2] = "20231025"       # pnr_creation_date
        row[3] = env              # envelope_number
        row[6] = "NH"             # altea_company_code (NH = ANA)
        row[27] = pax_cnt         # pax_count
        row[28] = "TYO123"        # credit_line_originating_office_id
        row[50] = dom_flag        # domestic_pnr_flag
        row[51] = "1" if dom_flag == "0" else "0" # international_pnr_flag
        
        # Timestamps
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        row[92] = now             # jst_create_datetime
        row[93] = now             # jst_update_datetime
        
        # Set all mandatory "NOT NULL" flag columns to "N"
        flag_indices = [37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 55, 56, 58, 59, 61, 62, 64, 65, 67, 68, 74, 75, 77, 78, 80, 81, 83, 84, 86, 87]
        for idx in flag_indices:
            row[idx] = "N"
            
        return row

    data = [
        create_header_row("ANA777", 1, 2, "1"), # Domestic ANA PNR
        create_header_row("ANA999", 1, 1, "0")  # International ANA PNR
    ]

    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header_cols)
        writer.writerows(data)
    
    print(f"Full Header CSV generated with {len(header_cols)} columns.")

def generate_full_infant_csv():
    file_path = 'data/raw/pax_infant.csv'
    
    # All 64 columns from your Infant DDL in exact order
    infant_cols = [
        "extract_date", "pnr_record_locator", "pnr_creation_date", "envelope_number",
        "parent_tattoo", "last_name", "last_name_key", "traveler_information_quantity",
        "first_name", "first_name_key", "identification_code_freetext", "infant_birth_date",
        "units_qualifier", "traveler_information_quantity_2", "pax_type_1", "pax_type_2",
        "unique_customer_id", "infant_seat_indicator_2", "traveler_identification_code",
        "pax_gender_type", "native_reference_name_flag", "native_displayed_name_flag",
        "native_romanization_method", "native_last_name", "native_last_name_key",
        "native_first_name", "native_first_name_key", "native_title",
        "non_native_reference_name_flag", "non_native_displayed_name_flag",
        "non_native_romanization_method", "non_native_last_name", "non_native_last_name_key",
        "non_native_first_name", "non_native_first_name_key", "non_native_title",
        "romanized_reference_name_flag", "romanized_displayed_name_flag",
        "romanized_romanization_method", "romanized_last_name", "romanized_last_name_key",
        "romanized_first_name", "romanized_first_name_key", "romanized_title",
        "romanized_extended_ascii_reference_name_flag", "romanized_extended_ascii_displayed_name_flag",
        "romanized_extended_ascii_romanization_method", "romanized_extended_ascii_last_name",
        "romanized_extended_ascii_last_name_key", "romanized_extended_ascii_first_name",
        "romanized_extended_ascii_first_name_key", "romanized_extended_ascii_title",
        "universal_reference_name_flag", "universal_displayed_name_flag",
        "universal_romanization_method", "universal_last_name", "universal_last_name_key",
        "universal_first_name", "universal_first_name_key", "universal_title",
        "jst_create_datetime", "jst_update_datetime", "update_container_id", "update_user_id"
    ]

    def create_infant_row(pnr, env, parent_tat, last, first, b_day):
        row = ["0"] * len(infant_cols)
        row[0], row[1], row[2], row[3] = "20231027", pnr, "20231025", env
        row[4], row[5], row[8], row[11] = parent_tat, last, first, b_day
        
        # Mandatory Flags (NOT NULL)
        flag_indices = [20, 21, 28, 29, 36, 37, 44, 45, 52, 53]
        for idx in flag_indices:
            row[idx] = "N"
            
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        row[60], row[61] = now, now
        return row

    data = [
        # Infant linked to Parent Tattoo 1 in PNR ANA777
        create_infant_row("ANA777", 1, "1", "SUZUKI", "JRO", "220101"),
        # Infant linked to Parent Tattoo 1 in PNR ANA999
        create_infant_row("ANA999", 1, "1", "TANAKA", "YUKI", "230520")
    ]

    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(infant_cols)
        writer.writerows(data)
    
    print(f"Full Infant CSV generated with {len(infant_cols)} columns.")


def generate_full_element_link_csv():
    file_path = 'data/raw/pax_element_link.csv'
    
    # All 11 columns from your Element Link DDL
    link_cols = [
        "extract_date", "pnr_record_locator", "pnr_creation_date", "envelope_number",
        "pax_tattoo", "element_tattoo", "element_type", "jst_create_datetime",
        "jst_update_datetime", "update_container_id", "update_user_id"
    ]

    def create_link_row(pnr, env, pax_tat, ele_tat, ele_type):
        row = ["0"] * len(link_cols)
        row[0], row[1], row[2], row[3] = "20231027", pnr, "20231025", env
        row[4], row[5], row[6] = pax_tat, ele_tat, ele_type
        
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        row[7], row[8] = now, now
        return row

    data = [
        # Linking Passenger 1 to a Ticket (TKT)
        create_link_row("ANA777", 1, "1", "T-999001", "TKT"),
        # Linking Passenger 1 to a Seat (ST)
        create_link_row("ANA777", 1, "1", "S-14A", "ST"),
        # Linking Passenger 2 to a Ticket
        create_link_row("ANA999", 1, "1", "T-999002", "TKT")
    ]

    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(link_cols)
        writer.writerows(data)
    
    print(f"Full Element Link CSV generated with {len(link_cols)} columns.")




if __name__ == "__main__":
    generate_full_pax_csv()
    generate_full_header_csv()
    generate_full_infant_csv()
    generate_full_element_link_csv()