from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator') # Use reverse

    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_endpoint_add_positive(self):
        data = {'a': 2.5, 'b': 3.7, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 6.2)
    
    def test_post_endpoint_add_positive_negative(self):
        data = {'a': 5.0, 'b': -2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.5)

    def test_post_endpoint_add_invalid_input(self):
        data = {'a': 3.14, 'b': 'abc', 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)

    def test_post_endpoint_add_missing_input(self):
        data = {'a': 7.8, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)
    
    def test_post_endpoint_subtract_positive(self):
        data = {'a': 10.5, 'b': 5.25, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.25)

    def test_post_endpoint_subtract_negative_from_positive(self):
        data = {'a': 7.8, 'b': -2.1, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 9.9)

    def test_post_endpoint_subtract_invalid_input(self):
        data = {'a': 5.5, 'b': 'abc', 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)

    def test_post_endpoint_subtract_missing_input(self):
        data = {'a': 12.3, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)

    def test_post_endpoint_multiply_positive(self):
        data = {'a': 2.5, 'b': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_endpoint_multiply_positive_negative(self):
        data = {'a': 3.2, 'b': -2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.4)

    def test_post_endpoint_multiply_invalid_input(self):
        data = {'a': 2.5, 'b': 'invalid', 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)

    def test_post_endpoint_multiply_missing_input(self):
        data = {'a': 2.5, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)
    
    def test_post_endpoint_divide_positive(self):
        data = {'a': 10.5, 'b': 2.5, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.2)
        
    def test_post_endpoint_divide_negative(self):
        data = {'a': -15.75, 'b': 3.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.25)
        
    def test_post_endpoint_divide_by_zero(self):
        data = {'a': 25.0, 'b': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        
    def test_post_endpoint_divide_invalid_input(self):
        data = {'a': 'abc', 'b': 5.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('a', response.data)

    def test_persistence_tC_001(self):
        data = {'a': 5, 'b': 5, 'operation': 'add'}
        self.client.post(self.calculator_url, data, format='json')

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.data['result'], 10.0)
    
    def test_persistence_tC_002(self):
        data1 = {'a': 0, 'b': 10, 'operation': 'add'}
        self.client.post(self.calculator_url, data1, format='json')
        data2 = {'a': 10, 'b': 5, 'operation': 'subtract'}
        self.client.post(self.calculator_url, data2, format='json')
        data3 = {'a': 5, 'b': 2, 'operation': 'multiply'}
        self.client.post(self.calculator_url, data3, format='json')

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.data['result'], 10.0)

    def test_reset_tc_reset_001(self):
        data = {'a': 5, 'b': 5.5, 'operation': 'add'}
        self.client.post(self.calculator_url, data, format='json')

        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.data['result'], 0.0)

    def test_reset_tc_reset_002(self):
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.data['result'], 0.0)

    def test_delete_no_calculator(self):
      Calculator.objects.all().delete()
      response = self.client.delete(self.calculator_url)
      self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
      self.assertEqual(response.data['error'], 'No calculator found')