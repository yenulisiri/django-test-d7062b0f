from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create(result=10.0)

    def test_calculator_serializer_valid_data(self):
        serializer = CalculatorSerializer(instance=self.calculator)
        self.assertEqual(serializer.data['result'], 10.0)
        self.assertEqual(serializer.data['id'], self.calculator.id)

    def test_calculator_serializer_invalid_data(self):
        pass

    def test_calculation_serializer_valid_data(self):
        data = {'a': 5.0, 'b': 2.5, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['a'], 5.0)
        self.assertEqual(serializer.validated_data['b'], 2.5)
        self.assertEqual(serializer.validated_data['operation'], 'add')

    def test_calculation_serializer_invalid_data_non_numeric(self):
        data = {'a': 5.0, 'b': 'abc', 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('b', serializer.errors)

    def test_calculation_serializer_invalid_data_missing_field(self):
        data = {'a': 5.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('b', serializer.errors)

    def test_calculation_serializer_invalid_data_invalid_operation(self):
        data = {'a': 5.0, 'b': 2.5, 'operation': 'invalid'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)