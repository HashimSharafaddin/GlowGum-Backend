# import os
#
# from django.contrib.auth.models import User
# from django.core.exceptions import ValidationError
# from rest_framework.response import Response
#
# from general_variables.models import GnrVariablesGroups,VariablesValue
# from .app_constants import GnrConstants as gnrCons
#
# def check_user_existence(user_name=None, user_id=None):
#     if user_name or user_id:
#         if user_name:
#             user_exists = User.objects.filter(username=user_name).exists()
#         elif user_id:
#             user_exists = User.objects.filter(id=user_id).exists()
#
#         if not user_exists:
#             return Response({'error': 'User does not exist'}, status=404)
#     return None
#
#
#
# Custom validator function to check file extension
import os

from rest_framework.exceptions import ValidationError


def validate_img_file_extension(value):
    ext = os.path.splitext(value.name)[1]  # Get file extension
    valid_extensions = ['.jpg', '.jpeg', '.png']
    if ext.lower() not in valid_extensions:
        raise ValidationError('Only JPG and PNG files are allowed.')

#
# def get_variable_desc(varValue, langId, keyCode):
#     variable = VariablesValue.objects.filter(VRBL_KEY_CODE=keyCode, VRBL_VAL=varValue)
#     if variable:
#         if langId == gnrCons.enLang:
#             return variable.VRBL_F_DSC
#
#         return variable.VRBL_L_DSC
#     else:
#         return ''
#

