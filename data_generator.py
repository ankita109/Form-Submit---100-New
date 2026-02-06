"""
Data Generator for Bulk Form Submissions
Generates unique data for each form submission
"""

import random

# List of Indian first names
FIRST_NAMES = [
    'Rahul', 'Priya', 'Amit', 'Sneha', 'Rajesh', 'Anjali', 'Vikram', 'Pooja',
    'Arjun', 'Kavita', 'Sanjay', 'Neha', 'Arun', 'Divya', 'Karan', 'Ritu',
    'Suresh', 'Meera', 'Nitin', 'Swati', 'Deepak', 'Anita', 'Manoj', 'Sunita',
    'Ashok', 'Rekha', 'Ramesh', 'Geeta', 'Vijay', 'Seema', 'Ajay', 'Nisha',
    'Ravi', 'Preeti', 'Sandeep', 'Asha', 'Prakash', 'Usha', 'Mohan', 'Lata',
    'Sunil', 'Vandana', 'Anil', 'Shobha', 'Pankaj', 'Madhuri', 'Naveen', 'Suman',
    'Rohit', 'Jyoti', 'Sachin', 'Kiran', 'Vishal', 'Manisha', 'Gaurav', 'Sapna',
    'Abhishek', 'Renu', 'Akash', 'Pallavi', 'Varun', 'Shilpa', 'Nikhil', 'Archana',
    'Siddharth', 'Tanvi', 'Harsh', 'Shruti', 'Yash', 'Aditi', 'Rohan', 'Simran',
    'Kunal', 'Payal', 'Ankit', 'Richa', 'Tarun', 'Megha', 'Mohit', 'Priyanka',
    'Aman', 'Komal', 'Sahil', 'Nikita', 'Aryan', 'Tanya', 'Karthik', 'Shreya',
    'Pranav', 'Aarti', 'Shubham', 'Vidya', 'Aditya', 'Radhika', 'Rishabh', 'Sonali',
    'Dhruv', 'Nidhi', 'Ishaan', 'Poonam', 'Ayush', 'Kavya'
]

# List of Indian last names
LAST_NAMES = [
    'Sharma', 'Verma', 'Kumar', 'Singh', 'Patel', 'Gupta', 'Reddy', 'Rao',
    'Nair', 'Iyer', 'Joshi', 'Desai', 'Mehta', 'Shah', 'Agarwal', 'Jain',
    'Malhotra', 'Kapoor', 'Chopra', 'Bhatia', 'Khanna', 'Sethi', 'Arora', 'Bansal',
    'Saxena', 'Sinha', 'Mishra', 'Pandey', 'Tiwari', 'Dubey', 'Chaudhary', 'Yadav',
    'Chauhan', 'Rathore', 'Rajput', 'Thakur', 'Pillai', 'Menon', 'Krishnan', 'Bose',
    'Das', 'Ghosh', 'Mukherjee', 'Chatterjee', 'Banerjee', 'Roy', 'Sen', 'Dutta',
    'Kulkarni', 'Deshpande', 'Patil', 'Jadhav', 'Pawar', 'Shinde', 'Naik', 'Sawant',
    'Hegde', 'Shetty', 'Kamath', 'Bhat', 'Rao', 'Murthy', 'Naidu', 'Reddy',
    'Varma', 'Prasad', 'Mohan', 'Raman', 'Swamy', 'Acharya', 'Bhatt', 'Trivedi',
    'Vyas', 'Upadhyay', 'Shukla', 'Dwivedi', 'Pathak', 'Chaturvedi', 'Dixit', 'Jha',
    'Choudhury', 'Bhattacharya', 'Mazumdar', 'Sarkar', 'Dey', 'Kar', 'Paul', 'Mitra',
    'Chakraborty', 'Ganguly', 'Sengupta', 'Dasgupta', 'Biswas', 'Saha', 'Mondal', 'Halder'
]

# List of designations
DESIGNATIONS = [
    'Manager', 'Senior Manager', 'Director', 'Senior Director', 'Vice President',
    'Assistant Manager', 'Team Leader', 'Project Manager', 'Program Manager',
    'Software Engineer', 'Senior Engineer', 'Technical Lead', 'Architect',
    'Consultant', 'Senior Consultant', 'Analyst', 'Senior Analyst',
    'Executive', 'Senior Executive', 'Officer', 'Senior Officer',
    'Coordinator', 'Administrator', 'Supervisor', 'Specialist',
    'Developer', 'Designer', 'Researcher', 'Scientist', 'Professor',
    'Associate Professor', 'Assistant Professor', 'Lecturer', 'Teacher',
    'Principal', 'Head', 'Chief', 'President', 'Secretary', 'Treasurer'
]

# List of organization names
ORGANIZATIONS = [
    'Tech Solutions Pvt Ltd', 'Global Services India', 'Innovation Labs',
    'Digital Enterprises', 'Smart Systems Ltd', 'Future Technologies',
    'Advanced Solutions', 'Premier Consultants', 'Elite Services',
    'Professional Associates', 'Strategic Partners', 'Excellence Corp',
    'Quality Systems', 'Reliable Services', 'Trusted Solutions',
    'Dynamic Enterprises', 'Progressive Technologies', 'Modern Solutions',
    'Integrated Services', 'Comprehensive Solutions', 'Total Systems',
    'Complete Services', 'Universal Solutions', 'Global Technologies',
    'International Services', 'National Systems', 'Regional Solutions',
    'Local Services', 'Community Organizations', 'Social Enterprises',
    'Development Associates', 'Research Institute', 'Training Academy',
    'Education Foundation', 'Welfare Society', 'Public Services',
    'Government Department', 'Municipal Corporation', 'District Office',
    'State Agency', 'Central Bureau', 'Administrative Services'
]

# List of Indian cities
CITIES = [
    'Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata',
    'Pune', 'Ahmedabad', 'Surat', 'Jaipur', 'Lucknow', 'Kanpur',
    'Nagpur', 'Indore', 'Thane', 'Bhopal', 'Visakhapatnam', 'Pimpri-Chinchwad',
    'Patna', 'Vadodara', 'Ghaziabad', 'Ludhiana', 'Agra', 'Nashik',
    'Faridabad', 'Meerut', 'Rajkot', 'Kalyan-Dombivali', 'Vasai-Virar', 'Varanasi',
    'Srinagar', 'Aurangabad', 'Dhanbad', 'Amritsar', 'Navi Mumbai', 'Allahabad',
    'Ranchi', 'Howrah', 'Coimbatore', 'Jabalpur', 'Gwalior', 'Vijayawada',
    'Jodhpur', 'Madurai', 'Raipur', 'Kota', 'Chandigarh', 'Guwahati',
    'Solapur', 'Hubli-Dharwad', 'Mysore', 'Tiruchirappalli', 'Bareilly', 'Aligarh',
    'Tiruppur', 'Moradabad', 'Jalandhar', 'Bhubaneswar', 'Salem', 'Warangal'
]

# List of Indian states
STATES = [
    'Maharashtra', 'Delhi', 'Karnataka', 'Tamil Nadu', 'Uttar Pradesh',
    'Gujarat', 'Rajasthan', 'West Bengal', 'Madhya Pradesh', 'Telangana',
    'Andhra Pradesh', 'Kerala', 'Bihar', 'Punjab', 'Haryana',
    'Jharkhand', 'Odisha', 'Chhattisgarh', 'Uttarakhand', 'Goa',
    'Himachal Pradesh', 'Assam', 'Jammu & Kashmir', 'Chandigarh'
]

# Email domains
EMAIL_DOMAINS = [
    'gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'rediffmail.com',
    'company.com', 'organization.in', 'enterprise.co.in', 'services.com'
]

# Fixed project choice (as per requirement)
PROJECT_CHOICE = 'Behavioural Transformation through Cultural Integration for Wildlife Protection in Palamu Tiger Reserve - Palamu Tiger Reserve, Jharkhand Forest Department'

# Terms acceptance
TERMS_ACCEPTANCE = 'I accept the terms & conditions'

# Captcha answer
CAPTCHA_ANSWER = '70'


def generate_mobile_number():
    """Generate a valid Indian mobile number"""
    # Indian mobile numbers start with 6, 7, 8, or 9
    first_digit = random.choice(['6', '7', '8', '9'])
    remaining_digits = ''.join([str(random.randint(0, 9)) for _ in range(9)])
    return first_digit + remaining_digits


def generate_email(first_name, last_name):
    """Generate an email address"""
    # Create variations
    variations = [
        f"{first_name.lower()}.{last_name.lower()}",
        f"{first_name.lower()}{last_name.lower()}",
        f"{first_name.lower()}_{last_name.lower()}",
        f"{first_name[0].lower()}{last_name.lower()}",
        f"{first_name.lower()}{random.randint(1, 999)}"
    ]
    
    username = random.choice(variations)
    domain = random.choice(EMAIL_DOMAINS)
    
    return f"{username}@{domain}"


def generate_single_entry(index=1):
    """Generate a single form entry with unique data"""
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    
    return {
        'first_name': first_name,
        'last_name': last_name,
        'designation': random.choice(DESIGNATIONS),
        'email': generate_email(first_name, last_name),
        'organization_name': random.choice(ORGANIZATIONS),
        'organization_city': random.choice(CITIES),
        'organization_state': random.choice(STATES),
        'mobile_number': generate_mobile_number(),
        'project_choice': PROJECT_CHOICE,
        'terms_acceptance': TERMS_ACCEPTANCE,
        'captcha': CAPTCHA_ANSWER
    }


def generate_bulk_data(count=100):
    """Generate multiple form entries"""
    data_list = []
    
    for i in range(count):
        entry = generate_single_entry(i + 1)
        data_list.append(entry)
    
    return data_list


def save_to_csv(data_list, filename='form_data.csv'):
    """Save generated data to CSV file"""
    import csv
    
    if not data_list:
        return
    
    keys = data_list[0].keys()
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data_list)
    
    print(f"✓ Data saved to {filename}")


if __name__ == "__main__":
    # Test data generation
    print("Generating sample data...")
    sample_data = generate_bulk_data(5)
    
    for i, entry in enumerate(sample_data, 1):
        print(f"\nEntry {i}:")
        print(f"  Name: {entry['first_name']} {entry['last_name']}")
        print(f"  Email: {entry['email']}")
        print(f"  Mobile: {entry['mobile_number']}")
        print(f"  City: {entry['organization_city']}, {entry['organization_state']}")
    
    # Save to CSV
    save_to_csv(sample_data, 'sample_data.csv')
