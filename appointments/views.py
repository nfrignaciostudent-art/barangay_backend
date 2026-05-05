from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Appointment, TimeSlot, User

@api_view(['GET'])
def get_appointments(request):
    user_id = request.query_params.get('user_id')
    role    = request.query_params.get('role', 'resident')

    if role == 'staff':
        appointments = Appointment.objects.all()
    else:
        appointments = Appointment.objects.filter(resident_id=user_id)

    data = [{
        'appointment_id': a.id,
        'resident_name':  a.resident.name,
        'service_type':   a.service_type,
        'date':           str(a.date),
        'time_slot':      a.time_slot,
        'status':         a.status,
    } for a in appointments]

    return Response({'status': 'success', 'data': data})


@api_view(['POST'])
def book_appointment(request):
    resident_id  = request.data.get('resident_id')
    service_type = request.data.get('service_type')
    date         = request.data.get('date')
    time_slot    = request.data.get('time_slot')

    if not all([resident_id, service_type, date, time_slot]):
        return Response({'status': 'error', 'message': 'Missing fields.'},
                        status=status.HTTP_400_BAD_REQUEST)

    # Validate slot
    slot = TimeSlot.objects.filter(date=date, time=time_slot, is_available=True).first()
    if not slot:
        return Response({'status': 'error', 'message': 'Time slot unavailable.'},
                        status=status.HTTP_400_BAD_REQUEST)

    # Process - get resident
    try:
        resident = User.objects.get(id=resident_id)
    except User.DoesNotExist:
        return Response({'status': 'error', 'message': 'Invalid resident.'},
                        status=status.HTTP_400_BAD_REQUEST)

    # Save appointment
    appt = Appointment.objects.create(
        resident=resident, service_type=service_type,
        date=date, time_slot=time_slot, status='pending'
    )
    slot.is_available = False
    slot.save()

    return Response({
        'status': 'success',
        'message': 'Appointment booked successfully.',
        'data': {'appointment_id': appt.id, 'status': appt.status}
    }, status=status.HTTP_201_CREATED)


@api_view(['PATCH'])
def update_appointment_status(request, pk):
    role       = request.data.get('role')
    new_status = request.data.get('status')

    if role != 'staff':
        return Response({'status': 'error', 'message': 'Access denied.'},
                        status=status.HTTP_403_FORBIDDEN)

    try:
        appt = Appointment.objects.get(id=pk)
    except Appointment.DoesNotExist:
        return Response({'status': 'error', 'message': 'Appointment not found.'},
                        status=status.HTTP_404_NOT_FOUND)

    appt.status = new_status
    appt.save()

    return Response({
        'status': 'success',
        'message': 'Appointment status updated.',
        'data': {'appointment_id': appt.id, 'status': appt.status}
    })
