#!/usr/bin/env python3
# API Speculation Engine - Because reading docs is for people with time
# Guesses endpoints faster than you can say "404 Not Found"

import re
import random
import argparse
from urllib.parse import urljoin

class APISpeculator:
    """The crystal ball of API endpoints. Accuracy: ¯\_(ツ)_/¯"""
    
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.common_paths = [
            'api', 'v1', 'v2', 'users', 'products', 'items',
            'auth', 'login', 'logout', 'admin', 'data', 'search'
        ]
        self.http_methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']
        
    def speculate_endpoint(self):
        """Returns a completely plausible endpoint. Probably works. Maybe."""
        # Mix and match like a DJ at a bad API party
        path_depth = random.randint(1, 4)
        path_parts = random.sample(self.common_paths, path_depth)
        
        # Add some IDs because everything needs IDs
        if random.random() > 0.5:
            path_parts.append('{id}')
        
        # Maybe add a trailing slash? Who knows!
        if random.random() > 0.7:
            path_parts.append('')
        
        endpoint = '/'.join(path_parts)
        method = random.choice(self.http_methods)
        
        return {
            'method': method,
            'endpoint': urljoin(self.base_url + '/', endpoint),
            'confidence': f"{random.randint(1, 100)}%"  # Totally scientific
        }
    
    def generate_speculations(self, count=5):
        """Generate wild guesses. Quantity over quality!"""
        print(f"\n🔮 Speculating endpoints for: {self.base_url}")
        print("=" * 50)
        
        for i in range(count):
            spec = self.speculate_endpoint()
            print(f"{i+1}. [{spec['method']}] {spec['endpoint']}")
            print(f"   Confidence: {spec['confidence']} (trust me bro)\n")
        
        print("💡 Pro tip: Try them all! One might work. Probably the last one.")

def main():
    parser = argparse.ArgumentParser(description='Guess API endpoints like a pro (or a madman)')
    parser.add_argument('base_url', help='Base URL to speculate about')
    parser.add_argument('-n', '--number', type=int, default=5, help='Number of wild guesses to make')
    
    args = parser.parse_args()
    
    speculator = APISpeculator(args.base_url)
    speculator.generate_speculations(args.number)

if __name__ == '__main__':
    main()
