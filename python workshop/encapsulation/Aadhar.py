class Aadhar:
    def __init__(self, name ,  aadhar_number,dob, finger_print, retina):
        self.name=name
        self.aadhar_number=aadhar_number
        self._finger_print=finger_print
        self.__retina=retina

    def display_userData(self):
        print(f" Retina :{self.__retina}, self.Aadhar_number : {self.aadhar_number}")

var=Aadhar("Pooja.K", 123456, "3-jan-2003" , "wsghjxcvbrt", 347448)
var.display_userData()



