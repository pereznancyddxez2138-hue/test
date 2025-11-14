#!/usr/bin/env python3
"""
Simple Python script for making API requests
Demonstrates GET and POST requests with error handling
"""

import requests
import json


def make_get_request(url, params=None):
    """
    Make a GET request to the specified URL

    Args:
        url (str): The API endpoint URL
        params (dict): Optional query parameters

    Returns:
        dict: Response data or error information
    """
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Raise an error for bad status codes

        print(f"✓ GET request successful - Status: {response.status_code}")
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"✗ GET request failed: {e}")
        return None


def make_post_request(url, data=None, headers=None):
    """
    Make a POST request to the specified URL

    Args:
        url (str): The API endpoint URL
        data (dict): Data to send in the request body
        headers (dict): Optional request headers

    Returns:
        dict: Response data or error information
    """
    try:
        response = requests.post(url, json=data, headers=headers, timeout=10)
        response.raise_for_status()

        print(f"✓ POST request successful - Status: {response.status_code}")
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"✗ POST request failed: {e}")
        return None


def main():
    """Main function demonstrating API requests"""

    # Example 1: GET request to fetch data
    print("\n--- Example 1: GET Request ---")
    url = "https://jsonplaceholder.typicode.com/posts/1"
    result = make_get_request(url)

    if result:
        print(f"Title: {result.get('title')}")
        print(f"Body: {result.get('body')[:50]}...")

    # Example 2: GET request with query parameters
    print("\n--- Example 2: GET Request with Parameters ---")
    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": 1}
    results = make_get_request(url, params=params)

    if results:
        print(f"Found {len(results)} posts for user 1")

    # Example 3: POST request to create data
    print("\n--- Example 3: POST Request ---")
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        "title": "My New Post",
        "body": "This is the content of my post",
        "userId": 1
    }
    result = make_post_request(url, data=data)

    if result:
        print(f"Created post with ID: {result.get('id')}")
        print(f"Title: {result.get('title')}")


if __name__ == "__main__":
    print("=== API Request Examples ===")
    main()
    print("\n=== Done ===")
