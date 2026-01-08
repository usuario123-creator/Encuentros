
from django import forms
from .models import Encuentro, Equipo
from django.core.exceptions import ValidationError

class EncuentroForm(forms.ModelForm):
    class Meta:
        model = Encuentro
        fields = [
            'id_torneo',
            'id_rama',
            'categoria',
            'equipo_local',
            'equipo_visitante',
            'id_arbitro',
            'fecha',
            'hora',
            'lugar',
            'jornada',
        ]
        labels = {
            'id_torneo': '🏆 Torneo',
            'id_rama': '👥 Rama',
            'categoria': '💪 Categoría',
            'equipo_local': '🏠 Equipo Local',
            'equipo_visitante': '🚗 Equipo Visitante',
            'id_arbitro': '👤 Árbitro',
            'fecha': '📅 Fecha',
            'hora': '🕑 Hora',
            'lugar': '📍 Lugar',
            'jornada': '⚔️ Jornada',
        }
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'hora': forms.TimeInput(attrs={'type': 'time'}),
        }

    # -------------------------------
    #   FILTRO DE EQUIPOS POR RAMA
    # -------------------------------
    def __init__(self, *args, **kwargs):
         super().__init__(*args, **kwargs)

         # Si el usuario seleccionó rama en POST
         if 'id_rama' in self.data:
             try:
                 rama_id = int(self.data.get('id_rama'))
                 self.fields['equipo_local'].queryset = Equipo.objects.filter(rama_id=rama_id)
                 self.fields['equipo_visitante'].queryset = Equipo.objects.filter(rama_id=rama_id)

                 self.fields['equipo_local'].initial = None
                 self.fields['equipo_visitante'].initial = None
             except (ValueError, TypeError):
                 pass

         # Si se está editando un encuentro
         elif self.instance.pk:
             rama_id = self.instance.id_rama_id
             self.fields['equipo_local'].queryset = Equipo.objects.filter(rama_id=rama_id)
             self.fields['equipo_visitante'].queryset = Equipo.objects.filter(rama_id=rama_id)

         # Si es formulario nuevo
         else:
             self.fields['equipo_local'].queryset = Equipo.objects.none()
             self.fields['equipo_visitante'].queryset = Equipo.objects.none()

    # -------------------------------
    #   VALIDACIONES PERSONALIZADAS
    # -------------------------------


# def __init__(self, *args, **kwargs):
#     super().__init__(*args, **kwargs)

#     # Obtener valores seleccionados en el form
#     rama_id = self.data.get('id_rama') or self.instance.id_rama_id
#     categoria_id = self.data.get('categoria') or self.instance.categoria_id

#     equipos = Equipo.objects.all()

#     # FILTRO POR RAMA (CAMPO REAL DEL MODELO)
#     if rama_id:
#         equipos = equipos.filter(rama_id=rama_id)

#     # FILTRO POR CATEGORÍA (CAMPO REAL DEL MODELO)
#     if categoria_id:
#         equipos = equipos.filter(categoria_id=categoria_id)

#     # Asignar queryset
#     self.fields['equipo_local'].queryset = equipos
#     self.fields['equipo_visitante'].queryset = equipos

#     # Si no hay rama seleccionada aún
#     if not rama_id:
#         self.fields['equipo_local'].queryset = Equipo.objects.none()
#         self.fields['equipo_visitante'].queryset = Equipo.objects.none()







    def clean(self):
        cleaned_data = super().clean()

        lugar = cleaned_data.get('lugar')
        fecha = cleaned_data.get('fecha')
        hora = cleaned_data.get('hora')
        jornada = cleaned_data.get('jornada')
        arbitro = cleaned_data.get('id_arbitro')
        equipo_local = cleaned_data.get('equipo_local')
        equipo_visitante = cleaned_data.get('equipo_visitante')

        # ❌ 1. CANCHA OCUPADA
        if lugar and fecha and hora and jornada:
            conflicto = Encuentro.objects.filter(
                lugar=lugar,
                fecha=fecha,
                hora=hora,
                jornada=jornada,
            )
            if self.instance.pk:
                conflicto = conflicto.exclude(pk=self.instance.pk)

            if conflicto.exists():
                raise forms.ValidationError(
                    "⚠️ Ya existe un encuentro programado en esta cancha, fecha y hora en esta jornada."
                )

        # ❌ 2. ÁRBITRO OCUPADO A LA MISMA HORA
        if arbitro and fecha and hora and jornada:
            conflicto_arbitro = Encuentro.objects.filter(
        id_arbitro=arbitro,
        fecha=fecha,
        hora=hora,
        jornada=jornada,   # ← ESTA LÍNEA ES LO QUE ME PEDISTE
    )

        if self.instance.pk:
            conflicto_arbitro = conflicto_arbitro.exclude(pk=self.instance.pk)

        if conflicto_arbitro.exists():
            raise forms.ValidationError(
            "⚠️ Este árbitro ya tiene un partido asignado en esta fecha, hora y jornada."
        )

        # ❌ 3. EQUIPO LOCAL = VISITANTE
        if equipo_local and equipo_visitante and equipo_local == equipo_visitante:
            raise forms.ValidationError(
                "⚠️ El equipo local y visitante no pueden ser el mismo."
            )
        



        return cleaned_data
