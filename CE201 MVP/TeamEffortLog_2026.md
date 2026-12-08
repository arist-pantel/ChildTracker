# Team Effort Log
*In this section, add a heading for each team member, and under it add the sub headings "Sprint 1, Sprint 2, ..., Sprint N", as illustrated below.  Each team member can be responsible for writing their own section.*

## Delyth Nwakuna

### Sprint 1 (University Weeks 3-4):

* I researched applications that are similar to the final product that we are producing for the project and documented these under the "similar applications.docx" file in the Documents section of the Tuleap project. In this document I included similarities with the final product, why users love the app and examples of what the UI looks like so we could use this as a base for what we would go on to produce.
* Task 1: [#24095 - MVP Design Requirement - Insert data about children](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=24095) This was the first task assigned to me for the project, which is the insertion of data into the child tracker application. This is just a broad task so it's still in progress as it includes adding all the individual features of the application such as sleeping habits and feeding habits.

### Sprint 2 (University Weeks 5-6):

* Task 2: [#28155 - Add basic sleep input](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=28155) Assigned and completed in sprint 2. Spent 2 hours implementing the logging sleep feature. Relevant commit: [72b56df5a4 - Sleep input - 7 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=72b56df5a4f89520b4885dff8eec8bffdc4abf68)

### Sprint 3 (University Weeks 7-9):

* The main focus for this sprint was finalising the MVP, so I began working on some of the documents included in the MVP which mainly included the Project Management and Team Effort Log sections.
* Linked relevant user stories to my smaller tasks and linked these to the sprints and tasks.
* Task 3: [#28420 - Add basic feeding input](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=28420) Assigned and completed in sprint 3. Spent around 2 hours implementing the feature where users can add details about their children's feeding habits. Relevant commit: [5532926f5b - Added food Tracking feature - 18 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=5532926f5bf3373991cb55a9f437fb5c4d987427)


## Aristomenis Pantelopoulos

### MVP storage task — University Weeks 4–6

My main task is [#24681 — MVP design requirement-Store data](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=24681), which is assigned to me. I created it on 28 October 2026 and it is still **In Progress**. I have spent approximately **20 hours in total** on my contributions so far.

#### Database storage and testing

- I set up SQLite storage for child profiles and sleep records. I added the database tables and functions for saving entries, with checks for missing values, invalid dates and incorrect child IDs.
- I added an interactive storage demo so I could enter a sleep session and read the saved records back.
- I committed the child and sleep storage on 7 November 2026.
- I then worked on connecting the existing sleep input and child deletion code to the same database. I committed these changes on 11 November 2026.
- I added nappy storage with the options wet, soiled, mixed and dry. Each entry includes the child ID and the date and time of the change.
- I added temperature storage for Celsius and Fahrenheit readings, keeping the value and unit entered by the user. I also updated child deletion to include the new record types.
- I checked the storage using a temporary database. The checks covered saving and reading records after reopening the database, rejecting invalid entries and removing a child's related records.
- I committed the nappy and temperature changes on 12 November 2026. These storage changes are implemented, but the overall task is still In Progress because the application still needs further integration.

Relevant commits in the team's Tuleap Git repository

- [4f24cfbfe7 — Child profiles and sleep storage — 7 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=4f24cfbfe78f7f8599dc80dcc894f434777c2217)
- [a1180bd53e — Shared database integration — 11 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=a1180bd53eb0b61b10e10fcd3dd029a5db7e7727)
- [4744143c75 — Nappy and temperature storage — 12 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=4744143c7532f0404dc48af20900ce56a88b3d06)

#### Design documentation

- I added the team's design document to the repository on 4 November 2026 so it was available alongside the code.
- The document covers the planned features and how users would move through the app.

[af00780c80 — Design document commit — 4 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=af00780c803652d39c221693a0a5669c75e94b1d)

### Report preparation — University Week 9

- I put together the requirements and risk assessment using our planning document and Tuleap records.
- I included the six user stories, functional and non-functional requirements, a use case and feeding entry rules.
- I added the three risks with their owners, ratings and current statuses.

[Requirements and Risk Assessment](RequirementsAndRiskAssessment_2026.md)

### Time spent

I estimate that I have spent about 20 hours across these contributions. I have not recorded a separate hour total for each activity.


## Dhananjay Achall

## Code written Week 7-9
* Front end - Index page - I have written the index page for the aplication - The main App front end
* Front end - CSS - I have written the styles for the aplication
* Front end - analysis.js - the breakdown of data for usability in the front end
* Front end - API-JS - Connecting the back end DB to the front end
* Front end - app.js - main app function - Buttons, main fetures
* Front end - Chart.js written to display data as charts
* Front end - temp_needtodo_thing_demo_data.js - Demonstrative data used to prove it all works
* Front end - temp_needtodo_thing_store.js - a perlimanary store until all code is done for the storage file (mostly done)
* Front end - validation.js validation of user inputs and submition of data
* Front end- PHP implementation temp Temporary db.php and storage.php  a base skelleton until the db files are converted to PHP files.

## Product demonstation mvp file
* written the demonstration file for the aplication - screen shots and stress testing (that hasnt made it until the final vertion) 

## summery 
* I have written the entire front end of the aplication with back end implimentation and space for future code -
* wrote the product demonstation code as I have the knowladge of the front end code to write this code.
* written some of the back end to ensure functional code for front end

# Time taken
* code 5-6 hours the majority of this was done in two sessions
* product demonstation 2 1/2 hours
* updating tuleap and logging work 2 hours 
* Total time taken ~10 1/2 hours


## Daniel Little

### MVP Design Requirement - Withdrawing data - University week 3 - 9

* I was tasked with the [#24094 MVP Design Requirement - Withdrawing Data](https://csee-tuleap.essex.ac.uk/plugins/tracker/?aid=24094)
* This task is still being worked on and I have spent 10 hours on this project so far.

### Child deletion feature - University Week 4 - 9

* I designed a delete file. I added a connection to the database to allow the child data to be selected and deleted.
* I added an input feature to allow for specific child ids to be searched for. This feature was tested and exception
  arguments were added for if the id doesn't exist or if the input is not an integer.
* I added the delete executions that would delete the child data from the database if it matched the inputted id.
* I committed this file on 10th November 2026.
* After the database feature were completed I updated my delete file to also delete additional child data rom the database.
* I committed thus change on 1st December 2026.

### Design Documentation - University Week 3

* I created a design document where I researched the feature and looked at similar ones from other apps.
* This allowed us to gather an idea as to how our feature would look in the app.

### Tuleap Commits

* [28c29ba3c4 - Added basic method for deleting and withdrawing data for children and sleep records - 10 November 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=28c29ba3c4fbeea92cab3439e3cf030d0acb78f6)

* [5de0de855e - Updated delete feature to include feeding, nappy and temperature records - 1 December 2026](https://csee-tuleap.essex.ac.uk/plugins/git/g201053/main?a=commit&h=5de0de855ed8f3b378637a1b4e2d3ab3d7f62933)

## Cameron Bew

### Sprint 1 (University Weeks 3-4):

* I researched similar websites/ apps to our project, drawing inspiration and designs features to be implemented for our MVP and beyond.
* I also spent time researching how to develop my chosen project feature, looking into how those other websites complete similar tasks and weighing the pros and cons of each method before coming to an informed decision.
* helped come up with initial user stories to aid in out project structure.

### MVP Design Requirement - Loading data from database and displaying in as a graph

* I was tasked with loading and displaying data from the database
* This is still being worked on as the back end develops and changes

##  Fabian Halili

### Sprint 1 (University Weeks 2-4):

* When I joined, I was told to start making a basic GUI for the website. I started off with the html and css of the website so that there was basic layout. This took me an hour to complete.
* I then started to add javascript to the website to add functionality such as being able to add a child profile and being able to add things like when did they sleep and what did they feed their child. This took me 2 and a half hours to complete.
* However, another group memeber started to create and finish the front end for the project meaning I haven't added anything towards the project so far so I need to ask what I can do for the project to help out.
