from urlextract import URLExtract

def get_stats(df , selected_user):
  if selected_user != "Overall":
    #number of messages
    filtered_df = df[df['user'] == selected_user]
  
  else:
    filtered_df = df
  
  
  #total number of words
  words = []
  links = []
  extractor = URLExtract()
  for message in filtered_df['messages']:
      words.extend(message.split()) 
      links.extend(extractor.find_urls(message))
  #media messages
  media_messages = filtered_df[filtered_df['messages'].str.contains("<Media omitted>" , na = False)].shape[0]


  return filtered_df.shape[0] , len(words) , media_messages , filtered_df , len(links)

