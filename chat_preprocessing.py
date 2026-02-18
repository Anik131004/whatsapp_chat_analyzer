import re
import pandas as pd

def preprocess_chat_data(raw_chat_data):
    # Split messages and extract dates
    messages = re.split(r"\d{2}/\d{2}/\d{4}, \d{2}:\d{2} -", raw_chat_data)
    messages = messages[1:] # Remove the first empty string or group info
    dates = re.findall(r"\d{2}/\d{2}/\d{4}, \d{2}:\d{2} -", raw_chat_data)

    # Create DataFrame
    df = pd.DataFrame({"user_messages" : messages , "dates" : dates})

    # Convert dates to datetime objects and extract components
    df["Dates"] = pd.to_datetime(df["dates"], format="%d/%m/%Y, %H:%M -", errors="coerce")
    df["year"] = df["Dates"].dt.year
    df["month"] = df["Dates"].dt.month
    df["day"] = df["Dates"].dt.day

    # Drop original date columns as they are no longer needed
    df.drop(columns = ["dates", "Dates"], inplace = True)

    # Split user and message content
    df[['user', 'messages']] = df['user_messages'].str.split(': ', n=1, expand=True)

    # Drop the original user_messages column
    df.drop("user_messages" ,axis = 1, inplace=True)

    # Filter out rows where messages are null (e.g., initial chat setup messages)
    df = df[df["messages"].notna()]

    return df


