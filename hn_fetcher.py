import requests
import json

def get_top_hn_stories(num_stories=5):
    url = f'https://hacker-news.firebaseio.com/v0/topstories.json?print=pretty'
    response = requests.get(url)
    story_ids = response.json()

    stories = []
    for story_id in story_ids[:num_stories]:
        story_url = f'https://hacker-news.firebaseio.com/v0/item/{story_id}.json?print=pretty'
        story_response = requests.get(story_url)
        story_data = story_response.json()
        stories.append({
            'id': story_id,
        'title': story_data['title'],
            'url': story_data['url'],
            'points': story_data.get('score', 0),
            'author': story_data.get('by', 'Anonymous')
        })

    return stories

if __name__ == '__main__':
    top_stories = get_top_hn_stories()
    for i, story in enumerate(top_stories, 1):
        print(f"{i}. {story['title']} (https://news.ycombinator.com/item?id={story['id']})")
        print(f"   Points: {story['points']} | Author: {story['author']}")
        print('-' * 80)