# Interview notes

## Page Objects Model Pros and Cons
Page Objects Model is best suited for applications which have multiple pages or states.
Each of which have fields which can be uniquely referenced with respect to the page.


### __Advantages:__

#### **Object Repository:**

- You can create an Object Repository of the fields segmented page-wise. 
  - This as a result provides a Page Repository of the application as well. Each page will be defined as a java class. All the fields in the page will be defined in an interface as members. The class will then implement the interface.
- Functional Encapsulation: 
  - All possible functionality or operations that can be performed on a page can be defined and contained within the same class created for each page. This allows for clear definition and scope of each page's functionality.
- Low maintenance: 
  - Any User Interface changes can swiftly be implemented into the interface as well as class.
- Programmer Friendly:
  -  Robust and more readable. The Object-oriented approach makes the framework programmer friendly.
- Low Redundancy: 
  - Helps reduce duplication of code. If the architecture is correctly and sufficiently defined, the POM gets more done in less code.
- Efficient & Scalable: 
  - Faster than other keyword-driven/data-driven approaches where Excel sheets are to be read/written.
- Helps with reusing code
- Readability and Reliability of scripts


#### **Disadvantages:**

-  High Setup Time & Effort: 
  - Initial effort investment in development of Automation Framework is high. This is the biggest weight of POM in case of web applications with hundreds/thousands of pages. It is highly suggested that if this model is decided to be implemented, then it should be done parallel to development of the application. Refer V-Model for Software Development Life Cycle.
- Skilled labor: 
  - Testers not technically sound or aware of programming best practices are a nightmare in this case. Perhaps this is the biggest mistake to make, employing unskilled labor in hopes of training them during implementation. Unskilled testers need to undergo a Training Boot Camp to be ready for such an undertaking. Also the Architecture of the framework should be defined clearly and completely before development in order to avoid any loopholes in later stages. Every application is different and it may require the automation framework to be significantly tailored towards it.
- Specific: 
  - Not a generic model. Automation Framework developed using POM approach is specific to the application. Unlike keyword-driven/data-driven frameworks, it is not a generic framework.


## My self

### Programiranje

## Rola u firmi




#### Pitanja

    - Bonusi
    - Putni troskovi
    - Prekovremeni
    - Parking




#### Posao
	- U software testing-u sam poprilicno dugo
	- deo sam proveo u test automatizaciji
	- Veterinar
	- Privatni posao sa izdavanjem apartmana



#### Radio sam

    - Protractor, Cypress, 
    - Selenium java, selenium python, 
    - appium

#### API testing

    - postman, 
    - restassured, 
    - sada trenutno krecemo sa requests-om 

#### dodatne tehnologije

    - git
	- Jenkins
    - rest api
    - cicd
    - docker
    - bash i scripting generalno

__Programiranje__

    - Naravno nije na nekom programerskom nivou mada za testing to nije toliko neophodno
    - Extract Parse i compare podataka (json), 
    - exceptioni, conditionals
    - Keep it simple
    - Veci impact ima dobra struktura i organizacija framework
        - Low maintenance
        - easy onoarding
        - envinronments
        - test suites
        - reporting
        - dokumentacija



#### Tipovi testiranja__

    - Web
    - Mobile
    - Hardware included



#### Moja pitanja

    - neke informacije o vasoj firmi
    - tehnologije koje koristite
    - kakvo je trenutno stanje u pogledu testiranja
    - ima li nesto sto je vec radjeno na pollju automatizacije
   


## Selenium Api

### Selenium Actions

- click
- sendkeys
- clear
- select


### Selenium Frames 

- cookies
- frames
- alerts

### Web elements
