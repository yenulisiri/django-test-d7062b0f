from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer, CalculationSerializer

class CalculatorAPIView(APIView):
    def get(self, request):
        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            a = serializer.validated_data['a']
            b = serializer.validated_data['b']
            operation = serializer.validated_data['operation']

            calculator, created = Calculator.objects.get_or_create(pk=1)

            try:
                if operation == 'add':
                    result = calculator.add(a, b)
                elif operation == 'subtract':
                    result = calculator.subtract(a, b)
                elif operation == 'multiply':
                    result = calculator.multiply(a, b)
                elif operation == 'divide':
                    result = calculator.divide(a, b)
                else:
                    return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

                calculator.result = result
                calculator.save()

                calculator_serializer = CalculatorSerializer(calculator)
                return Response(calculator_serializer.data, status=status.HTTP_200_OK)

            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                return Response({"error": "An unexpected error occurred"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        calculator = Calculator.objects.first()
        if calculator:
            calculator.clear()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"error": "No calculator found"}, status=status.HTTP_404_NOT_FOUND)