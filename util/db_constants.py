from util.app_constants import GnrConstants as gnrCons


class ConstantsCodes:
    inpt_typ_key_code = 'GNR_VAR_INPT_TYPS'


class TripStatus:
    future = 1
    waiting_start = 2
    in_way = 3
    ended = 4


class UserGender:
    male = 1
    female = 2


class PassengerType:
    Student = 1
    Instructor = 2
    Employee = 3


class UserGenderNames:
    ar_male = 'ذكر'
    en_male = 'Male'
    ar_female = 'أنثى'
    en_female = 'Male'


class PassengerTypeNames:
    ar_student = 'طالب'
    en_student = 'Student'
    ar_instructor = 'مدرس'
    en_instructor = 'Instructor'
    ar_employee = 'موظف'
    en_employee = 'Employee'


def getGenderNameByLang(gender_no, lang_id):
    if lang_id == gnrCons.arLang:
        if gender_no == UserGender.male:
            return UserGenderNames.ar_male
        elif gender_no == UserGender.female:
            return UserGenderNames.ar_male
        else:
            return ''
    elif lang_id == gnrCons.enLang:
        if gender_no == UserGender.male:
            return UserGenderNames.en_male
        elif gender_no == UserGender.female:
            return UserGenderNames.en_male
        else:
            return ''


def getUserTypeNameByLang(user_type_no, lang_id):
    if lang_id == gnrCons.arLang:
        if user_type_no == PassengerType.Student:
            return PassengerTypeNames.ar_student
        elif user_type_no == PassengerType.Instructor:
            return PassengerTypeNames.ar_instructor
        elif user_type_no == PassengerType.Employee:
            return PassengerTypeNames.ar_employee
        else:
            return ''
    elif lang_id == gnrCons.enLang:
        if user_type_no == PassengerType.Student:
            return PassengerTypeNames.en_student
        elif user_type_no == PassengerType.Instructor:
            return PassengerTypeNames.en_instructor
        elif user_type_no == PassengerType.Employee:
            return PassengerTypeNames.en_employee
        else:
            return ''


def getTripStatusByLang(status_no, lang_id):
    if status_no == TripStatus.future:
        if lang_id == gnrCons.arLang:
            return UserGenderNames.ar_male
        elif lang_id == gnrCons.enLang:
            return UserGenderNames.en_male

    elif status_no == TripStatus.waiting_start:
        if lang_id == gnrCons.arLang:
            return UserGenderNames.ar_male
        elif lang_id == gnrCons.enLang:
            return UserGenderNames.en_male

    elif status_no == TripStatus.in_way:
        if lang_id == gnrCons.arLang:
            return UserGenderNames.ar_male
        elif lang_id == gnrCons.enLang:
            return UserGenderNames.en_male

    elif status_no == TripStatus.ended:
        if lang_id == gnrCons.arLang:
            return UserGenderNames.ar_male
        elif lang_id == gnrCons.enLang:
            return UserGenderNames.en_male
    else:
        return ''
