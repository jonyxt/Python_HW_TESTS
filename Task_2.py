import requests
import unittest
import os

from dotenv import load_dotenv
from uuid import uuid4


class TestYADisk(unittest.TestCase):
    def setUp(self):
        load_dotenv()
        self.url_ya_disk = 'https://cloud-api.yandex.net/v1/disk'
        self.url_ya_disk_folder = 'https://cloud-api.yandex.net/v1/disk/resources'
        self.headers = {'Authorization': f'OAuth {os.getenv('TOKEN')}'}
        self.test_folder_name = f'test-folder-{uuid4()}'

    def tearDown(self):
        del self.url_ya_disk, self.headers,  self.test_folder_name, self.url_ya_disk_folder

    def test_ya_token(self):
        response = requests.get(self.url_ya_disk, headers=self.headers)
        self.assertEqual(response.status_code, 200,
                         msg=f'Ошибка при авторизации с токеном: {response.text}')

    def test_create_and_delete_folder_good(self):
        folder_path = f'disk:/{self.test_folder_name}'
        response = requests.put(self.url_ya_disk_folder, headers=self.headers,
                                params={'path': folder_path})
        self.assertEqual(response.status_code, 201,
                         msg=f'Ошибка создания папки: {response.text}')
        requests.delete(self.url_ya_disk_folder, headers=self.headers,
                                params={'path': folder_path, 'permanently': 'true'})

    def test_create_and_delete_folder_bad(self):
        folder_path = f'disk:////{self.test_folder_name}'
        response = requests.put(self.url_ya_disk_folder, headers=self.headers,
                                params={'path': folder_path})
        self.assertEqual(response.status_code, 201,
                         msg=f'Ошибка создания папки: {response.text}')
        requests.delete(self.url_ya_disk_folder, headers=self.headers,
                                params={'path': folder_path, 'permanently': 'true'})