"""
### Profitable App Profiles for the App Store and Google Play Markets
Our aim in this project is to find mobile app profiles that are profitable for the App Store and Google Play markets. We're working as data analysts for a company that builds Android and iOS mobile apps, and our job is to enable our team of developers to make data-driven decisions with respect to the kind of apps they build.

At our company, we only build apps that are free to download and install, and our main source of revenue consists of in-app ads. This means that our revenue for any given app is mostly influenced by the number of users that use our app. Our goal for this project is to analyze data to help our developers understand what kinds of apps are likely to attract more users.
"""

## Opening and Exploring the Data
from csv import reader

### The Google Play data set ###
opened_file = open('googleplaystore.csv', encoding = 'utf-8')
read_file = reader(opened_file)
android = list(read_file)
android_header = android[0]
android = android[1:]

### The App Store data set ###
opened_file = open('AppleStore.csv', encoding = 'utf-8')
read_file = reader(opened_file)
ios = list(read_file)
ios_header = ios[0]
ios = ios[1:]

# To simplify the process of examining both data sets, we’ll start by creating a function called explore_data(). This function will allow us to repeatedly inspect specific rows in a cleaner, more readable format. We’ll also include an option that lets us display the number of rows and columns in any given data set.

def explore_data(dataset, start, end, rows_and_columns=False):
    dataset_slice = dataset[start:end]    
    for row in dataset_slice:
        print(row)
        print('\n') # adds a new (empty) line between rows
        
    if rows_and_columns:
        print('Number of rows:', len(dataset))
        print('Number of columns:', len(dataset[0]))

print(android_header)
print('\n')
explore_data(android, 0, 3, True)

# The Google Play data set has 10841 apps and 13 columns. For the purpose of our analysis, we are using the columns 'App', 'Category', 'Reviews', 'Installs', 'Type', 'Price', and 'Genres'
print(ios_header)
print('\n')
explore_data(ios, 0, 3, True)

# The iOS data set has 7197 apps and 16 columns. In this data set we are using 'track_name', 'currency', 'price', 'rating_count_tot', 'rating_count_ver', and 'prime_genre'.

## Deleting Wrong Data
# The Google Play data set has a dedicated discussion section, and we can see that one of the discussions outlines an error for row 10472. 

print(android[10472])  # incorrect row
print('\n')
print(android_header)  # header
print('\n')
print(android[0])      # correct row

# The rating on this row is 19, clearly off because the maximum rating for a app in Google Play is 5. Because of that, we'll delete this row.

print(len(android))
del android[10472]
print(len(android))

## Removing Duplicate Entries
# Let's check if there are any duplicates in the data set

for app in android:
    name = app[0]
    if name == 'Instagram':
        print(app)

duplicate_apps = []
unique_apps = []

for app in android:
    name = app[0]
    if name in unique_apps:
        duplicate_apps.append(name)
    else:
        unique_apps.append(name)
    
print('Number of duplicate apps:', len(duplicate_apps))
print('\n')
print('Examples of duplicate apps:', duplicate_apps[:15])

"""
We want to avoid counting the same app multiple times during our analysis, so it’s necessary to eliminate duplicate entries and keep just one record for each app. Although we could simply delete duplicates at random, there’s a more meaningful approach.

If you look at the Instagram rows we displayed earlier, the key difference appears in the fourth column, which represents the number of reviews. These variations indicate that the data was gathered at different moments. This gives us a useful rule for deciding which row to keep. Instead of removing duplicates randomly, we’ll keep the version with the highest number of reviews, since a larger review count usually makes the rating more trustworthy.

To achieve this, we will:

Build a dictionary in which each key represents a unique app name, and each value corresponds to the highest review count recorded for that app.

Then use this dictionary to construct a cleaned data set that contains only one entry per app — specifically, the version with the largest number of reviews.

"""
reviews_max = {}

for app in android:
    name = app[0]
    n_reviews = float(app[3])
    
    if name in reviews_max and reviews_max[name] < n_reviews:
        reviews_max[name] = n_reviews
        
    elif name not in reviews_max:
        reviews_max[name] = n_reviews

# Since there are 1181 cases of duplicates, the length of the dicionary should be equal to the difference between the len of our data set and 1181.
print('Expected length:', len(android) - 1181)
print('Actual length:', len(reviews_max))

# Now we can use the reviews_max dictionary to filter out the duplicate entries. For apps that appear more than once, we’ll keep only the version with the largest number of reviews, ensuring that each app is represented by its most reliable and up‑to‑date record.

android_clean = []
already_added = []

for app in android:
    name = app[0]
    n_reviews = float(app[3])
    
    if (reviews_max[name] == n_reviews) and (name not in already_added):
        android_clean.append(app)
        already_added.append(name)

# Checking if the new data set has 9659 rows.

explore_data(android_clean, 0, 3, True)

## Removing Non-English Apps

# If we check the data set, we can find non-english apps. Since these types of apps aren’t relevant to our analysis, we’ll exclude them from the data set. To avoid losing to much data, we'll only remove an app if its name has more than 3 non-ASCII characters.

#Example
print(ios[813][1])
print(ios[6731][1])

print(android_clean[4412][0])
print(android_clean[7940][0])

def is_english(string):
    non_ascii = 0
    
    for character in string:
        if ord(character) > 127:
            non_ascii += 1
    
    if non_ascii > 3:
        return False
    else:
        return True

print(is_english('Docs To Go™ Free Office Suite'))
print(is_english('Instachat 😜'))

# Using the function on both data sets

android_english = []
ios_english = []

for app in android_clean:
    name = app[0]
    if is_english(name):
        android_english.append(app)
        
for app in ios:
    name = app[1]
    if is_english(name):
        ios_english.append(app)
        
explore_data(android_english, 0, 3, True)
print('\n')
explore_data(ios_english, 0, 3, True)

## Isolating the Free Apps

android_final = []
ios_final = []

for app in android_english:
    price = app[7]
    if price == '0':
        android_final.append(app)
        
for app in ios_english:
    price = app[4]
    if price == '0.0':
        ios_final.append(app)
        
print(len(android_final))
print(len(ios_final))

## Most Common Apps by Genre
"""
As stated in the introduction, our goal is to identify which types of apps are most likely to draw a large user base, since the amount of revenue we generate depends heavily on how many people use our apps.

Since our ultimate objective is to launch the app on both the App Store and Google Play, we need to identify app profiles that perform well across both platforms. For example, a productivity app that incorporates gamification elements could be a strong candidate for success in both markets.

To start our analysis, we’ll look at the most common genres in each store. To do this, we’ll create a frequency table for the prime_genre column in the App Store dataset, and for the Genres and Category columns in the Google Play dataset.

We’re going to create two functions to help us analyze the frequency tables:

One function will compute frequency tables that express the values as percentages.

The other function will display those percentages in descending order.
"""

def freq_table(dataset, index):
    table = {}
    total = 0
    
    for row in dataset:
        total += 1
        value = row[index]
        if value in table:
            table[value] += 1
        else:
            table[value] = 1
    
    table_percentages = {}
    for key in table:
        percentage = (table[key] / total) * 100
        table_percentages[key] = percentage 
    
    return table_percentages


def display_table(dataset, index):
    table = freq_table(dataset, index)
    table_display = []
    for key in table:
        key_val_as_tuple = (table[key], key)
        table_display.append(key_val_as_tuple)
        
    table_sorted = sorted(table_display, reverse = True)
    for entry in table_sorted:
        print(entry[1], ':', entry[0])

# First we'll analise the prime_genre column of the App Store

display_table(ios_final, -5)

# More thant half (58,16%) are games, following by entertainment with 8% and photo and video with a close 5%.
# Overall, it appears that the App Store — at least the portion containing free English‑language apps — is largely filled with apps focused on entertainment, such as games, social networking, photo and video, sports, and music. In contrast, apps with more practical uses, like education, shopping, utilities, productivity, or lifestyle, are less common. Still, just because entertainment apps are more abundant doesn’t necessarily mean they attract the most users — the supply of apps in a category doesn’t always reflect the actual demand.

# Let’s move on by taking a closer look at the Genres and Category columns in the Google Play dataset, since both appear to be closely connected.
display_table(android_final, 1) 

# The situation on Google Play looks quite different: there are far fewer apps focused on entertainment, and a large portion of the catalog appears to consist of practical apps (family, tools, business, lifestyle, productivity, and so on). However, a closer look reveals that the family category — which represents nearly 19% of all apps — is largely made up of children’s games.

# Even so, practical apps appear to be more strongly represented on Google Play than on the App Store. This trend is also supported by the frequency table for the Genres column, which reinforces the idea that functional categories are more prominent on Google Play.

display_table(android_final, -4)

# The distinction between the Genres and Category columns isn’t entirely clear, but one thing that stands out is that the Genres column is far more detailed, containing a larger number of specific classifications. Since we’re currently interested in understanding the broader trends, we’ll focus only on the Category column moving forward.

# So far, our analysis shows that the App Store is heavily dominated by entertainment‑focused apps, whereas Google Play offers a more even mix of both practical and entertainment apps. The next step is to explore which types of apps tend to attract the largest number of users.

## Most Popular Apps by Genre on the App Store

# One approach to identifying the most popular genres — meaning those with the largest user base — is to compute the average number of installs for each genre. In the Google Play dataset, this information is available in the Installs column. However, the App Store dataset doesn’t include install counts. To work around this limitation, we’ll use the total number of user ratings (rating_count_tot) as a substitute measure of popularity.

# Below, we calculate the average number of user ratings for each genre in the App Store dataset.

genres_ios = freq_table(ios_final, -5)

for genre in genres_ios:
    total = 0
    len_genre = 0
    for app in ios_final:
        genre_app = app[-5]
        if genre_app == genre:            
            n_ratings = float(app[5])
            total += n_ratings
            len_genre += 1
    avg_n_ratings = total / len_genre
    print(genre, ':', avg_n_ratings)

# Navigation apps have the highest number of user reviews but heavily influenced by Waze and Google Maps that close to half a million user reviews together.

for app in ios_final:
    if app[-5] == 'Navigation':
        print(app[1], ':', app[5]) 

# The same applies to social networking apps and music apps.

for app in ios_final:
    if app[-5] == 'Reference':
        print(app[1], ':', app[5])

"""
Even so, this niche appears to have some promise. One possible approach would be to take another well‑known book and turn it into an app enriched with additional features beyond the plain text. These could include daily quotes, an audio version, quizzes related to the book, and more. We could also integrate a built‑in dictionary so users can look up words without leaving the app.

This concept aligns well with the fact that the App Store is heavily dominated by entertainment‑focused apps. That saturation suggests that a practical, value‑driven app might stand out more easily among the vast number of fun‑oriented options.

Other genres that show popularity include weather, books, food and drink, and finance. The book category overlaps somewhat with the idea we just described, but the remaining genres don’t seem particularly appealing for our goals:

Weather apps — users typically spend very little time in these apps, which limits the potential for ad‑based revenue. Additionally, accessing accurate real‑time weather data often requires paid APIs.

Food and drink — many top apps in this category belong to major chains like Starbucks, Dunkin’ Donuts, or McDonald’s. Creating a competitive app in this space would require actual food production and delivery logistics, which fall outside our company’s capabilities.

Finance apps — these involve sensitive tasks such as banking, bill payments, and money transfers. Developing such an app requires specialized financial expertise, and we’re not interested in hiring a finance professional solely for this purpose.
"""
## Most Popular Apps by Genre on Google Play

display_table(android_final, 5) # the Installs columns

"""
One limitation of this data is that it isn’t very precise. For example, when an app is listed as having 100,000+ installs, we can’t tell whether it actually has 100,000, 200,000, or even 350,000 installs. Fortunately, we don’t need exact figures for our analysis — our goal is simply to understand which app genres tend to attract the most users, not to measure user counts with perfect accuracy.

For that reason, we’ll keep the install numbers as they are. This means treating an app with 100,000+ installs as having exactly 100,000 installs, an app with 1,000,000+ installs as having 1,000,000 installs, and so on.

To run calculations, though, we must convert these install values into floats. That requires removing commas and plus signs; otherwise, the conversion will fail and produce an error. We’ll handle this cleaning step directly inside the loop below, where we also compute the average number of installs for each genre (category).
"""

categories_android = freq_table(android_final, 1)

for category in categories_android:
    total = 0
    len_category = 0
    for app in android_final:
        category_app = app[1]
        if category_app == category:            
            n_installs = app[5]
            n_installs = n_installs.replace(',', '')
            n_installs = n_installs.replace('+', '')
            total += float(n_installs)
            len_category += 1
    avg_n_installs = total / len_category
    print(category, ':', avg_n_installs)

# On average, communication apps receive the highest number of installs — about 38,456,119. This figure is significantly inflated by several extremely popular apps that exceed one billion installs (such as WhatsApp, Facebook Messenger, Skype, Google Chrome, Gmail, and Hangouts), along with others that fall into the 100‑million and 500‑million install ranges.

for app in android_final:
    if app[1] == 'COMMUNICATION' and (app[5] == '1,000,000,000+'
                                      or app[5] == '500,000,000+'
                                      or app[5] == '100,000,000+'):
        print(app[0], ':', app[5])

# If the communication apps are remove, the average would be reduced close to ten times.

under_100_m = []

for app in android_final:
    n_installs = app[5]
    n_installs = n_installs.replace(',', '')
    n_installs = n_installs.replace('+', '')
    if (app[1] == 'COMMUNICATION') and (float(n_installs) < 100000000):
        under_100_m.append(float(n_installs))
        
sum(under_100_m) / len(under_100_m)

# We observe a similar trend in the video players category, which ranks second with an average of 24,727,872 installs. This category is largely driven by major apps such as YouTube, Google Play Movies & TV, and MX Player. The same pattern appears in other categories as well — social apps (dominated by Facebook, Instagram, Google+, and others), photography apps (like Google Photos and popular editing tools), and productivity apps (including Microsoft Word, Dropbox, Google Calendar, Evernote, etc.).

# The Books and Reference category also appears to be quite popular, with an average of 8,767,811 installs. This makes it worth examining more closely, especially since we’ve already identified this genre as having potential on the App Store. Our goal is to recommend an app category that could perform well on both the App Store and Google Play, so this genre is a promising candidate.

# Let’s take a look at a few apps within this category and the number of installs they’ve received.

for app in android_final:
    if app[1] == 'BOOKS_AND_REFERENCE':
        print(app[0], ':', app[5])

# The Books and Reference category covers a wide range of apps — ebook readers and converters, digital library collections, dictionaries, language‑learning tools, programming tutorials, and more. However, the average is still pulled upward by a small group of extremely popular apps that dominate the category.
        
for app in android_final:
    if app[1] == 'BOOKS_AND_REFERENCE' and (app[5] == '1,000,000,000+'
                                            or app[5] == '500,000,000+'
                                            or app[5] == '100,000,000+'):
        print(app[0], ':', app[5])

# However, it looks like there are only a few very popular apps, so this market still shows potential. Let's try to get some app ideas based on the kind of apps that are somewhere in the middle in terms of popularity (between 1,000,000 and 100,000,000 downloads):

for app in android_final:
    if app[1] == 'BOOKS_AND_REFERENCE' and (app[5] == '1,000,000+'
                                            or app[5] == '5,000,000+'
                                            or app[5] == '10,000,000+'
                                            or app[5] == '50,000,000+'):
        print(app[0], ':', app[5])

"""
This niche appears to be dominated by ebook readers, file‑processing tools, and large collections of libraries and dictionaries, which means creating another similar app would place us in a highly competitive space.

We also notice a considerable number of apps centered around the Quran, suggesting that building an app based on a popular book can be profitable. This indicates that taking a well‑known — perhaps more recent — book and turning it into an app could perform well on both Google Play and the App Store.

However, since the market is already saturated with simple library‑style apps, we would need to offer additional features beyond just the text itself. Potential enhancements could include daily quotes, an audio version, quizzes related to the book, or even a built‑in discussion forum where users can share insights and interpretations.

## Conclusions

We’ve concluded that transforming a popular book — ideally a more recent one — into an app could be a profitable strategy for both Google Play and the App Store. Since both markets are already saturated with simple library‑style apps, we would need to offer additional features beyond the plain text of the book. These could include daily quotes, an audio version, interactive quizzes, or even a discussion forum where readers can share their thoughts.
"""
