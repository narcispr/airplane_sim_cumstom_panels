import usb_cdc
# import usb_hid


#from joystick_xl.hid import create_joystick

# Crea un dispositiu joystick HID custom
# joy = create_joystick()

# (Opcional) Mantén també teclat/ratolí si vols. Si no, deixa només el joystick.
# usb_hid.enable((joy,))


usb_cdc.enable(console=True, data=True)
