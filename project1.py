import csv
import requests
from bs4 import BeautifulSoup
import os

baseurl = "https://learncodewithdurgesh.com/courses"
resultfile = "courses.csv"

def scrapecourses(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Failed to fetch URL: {url} --> {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    courses = []

    # Step 1: All course cards
    course_cards = soup.select("div.course-container > div.relative.group")

    print(f"Found {len(course_cards)} courses")  # debug

    for card in course_cards:
        # Step 2a: Title
        title_tag = card.select_one("div.tracking-tight.text-base.font-semibold")
        title = title_tag.text.strip() if title_tag else "N/A"

        # Step 2b: Price
        price_tag = card.select_one("span.text-sm.font-bold")
        price = price_tag.text.strip() if price_tag else "Free"

        # Step 2c: Link
        link_tag = card.select_one("a.w-full")
        link = link_tag['href'] if link_tag and link_tag.has_attr('href') else "N/A"

        courses.append({
            "title": title,
            "price": price,
            "link": link
        })

    return courses

def saveToFile(data, filename):
    if os.path.isfile(filename):
        print(f"File '{filename}' already exists.")
    else:
        with open(filename, "w", encoding="utf-8", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=["title", "price", "link"])
            writer.writeheader()
            writer.writerows(data)
        print(f"File '{filename}' created and data written.")

def main():
    courses = scrapecourses(baseurl)
    if courses:
        saveToFile(courses, resultfile)
        print(f"Saved {len(courses)} courses to '{resultfile}'")
    else:
        print("No courses found.")

if __name__ == "__main__":
    main()
