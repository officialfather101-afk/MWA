"""
MECHANICAL WORKSHOP ASSISTANT
A beginner-friendly first-semester ICT project.

Run on a computer:
    pip install kivy
    python main.py

The same Python/Kivy project can be packaged for Android with Buildozer.
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp, sp


# -------------------- ENGINEERING CALCULATIONS --------------------

def calculate_force(mass, acceleration):
    """Force = mass x acceleration. Result is in newtons."""
    return mass * acceleration


def calculate_pressure(force, area):
    """Pressure = force / area. Result is in pascals."""
    if area <= 0:
        raise ValueError("Area must be greater than zero.")
    return force / area


def calculate_density(mass, volume):
    """Density = mass / volume. Result is in kg/m^3."""
    if volume <= 0:
        raise ValueError("Volume must be greater than zero.")
    return mass / volume


def rectangle_area(length, width):
    return length * width


def cylinder_volume(radius, height):
    """Volume = pi x radius squared x height."""
    if radius < 0 or height < 0:
        raise ValueError("Measurements cannot be negative.")
    return 3.14159 * radius * radius * height


# -------------------- UNIT CONVERSIONS --------------------

def convert_length(value, unit):
    conversions = {
        "mm to cm": value / 10,
        "cm to mm": value * 10,
        "mm to m": value / 1000,
        "m to mm": value * 1000,
        "inch to mm": value * 25.4,
        "mm to inch": value / 25.4
    }
    return conversions[unit]


def convert_mass(value, unit):
    conversions = {
        "kg to g": value * 1000,
        "g to kg": value / 1000,
        "kg to tonne": value / 1000,
        "tonne to kg": value * 1000
    }
    return conversions[unit]


def convert_temperature(value, unit):
    if unit == "C to F":
        return (value * 9 / 5) + 32
    return (value - 32) * 5 / 9


# -------------------- REUSABLE USER INTERFACE --------------------

def make_label(message, size=17, height=dp(48)):
    label = Label(
        text=message,
        font_size=sp(size),
        size_hint_y=None,
        height=height,
        halign="center",
        valign="middle",
        color=(0.12, 0.18, 0.25, 1),
        markup=True
    )
    # Wrap text to the screen width and grow if it needs more lines.
    label.bind(width=lambda w, width: setattr(w, "text_size", (width, None)))
    label.bind(texture_size=lambda w, ts: setattr(w, "height", max(height, ts[1])))
    return label


def make_button(message, callback, height=dp(48)):
    button = Button(
        text=message,
        size_hint_y=None,
        height=height,
        background_normal="",
        background_color=(0.10, 0.30, 0.48, 1),
        color=(1, 1, 1, 1),
        font_size=sp(16)
    )
    button.bind(on_press=callback)
    return button


def make_input(hint):
    return TextInput(
        hint_text=hint,
        multiline=False,
        size_hint_y=None,
        height=dp(46),
        font_size=sp(16),
        input_filter="float"
    )


# -------------------- MAIN APPLICATION --------------------

class WorkshopAssistantApp(App):

    def build(self):
        Window.clearcolor = (0.93, 0.95, 0.97, 1)
        self.manager = ScreenManager()
        self.manager.add_widget(self.create_home_screen())
        self.manager.add_widget(self.create_calculator_screen())
        self.manager.add_widget(self.create_converter_screen())
        self.manager.add_widget(self.create_tools_screen())
        self.manager.add_widget(self.create_maintenance_screen())
        self.manager.add_widget(self.create_safety_screen())
        self.manager.add_widget(self.create_measurement_screen())
        return self.manager

    def create_page(self, screen_name, title):
        screen = Screen(name=screen_name)
        main = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(9))

        heading = Label(
            text=title,
            size_hint_y=None,
            height=dp(58),
            font_size=sp(23),
            bold=True,
            color=(0.06, 0.20, 0.34, 1)
        )
        main.add_widget(heading)

        scroll = ScrollView()
        content = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(9),
            padding=(dp(3), dp(3))
        )
        content.bind(minimum_height=content.setter("height"))
        scroll.add_widget(content)
        main.add_widget(scroll)

        back = make_button("Back to Home", self.go_home, dp(44))
        main.add_widget(back)

        screen.add_widget(main)
        screen.content = content
        return screen

    def create_home_screen(self):
        screen = Screen(name="home")
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(18),
            spacing=dp(11)
        )

        layout.add_widget(Label(
            text="[b]MECHANICAL WORKSHOP[/b]\n[b]ASSISTANT[/b]",
            markup=True,
            font_size=sp(27),
            size_hint_y=None,
            height=dp(105),
            color=(0.05, 0.20, 0.34, 1)
        ))
        layout.add_widget(make_label(
            "A simple engineering helper for students and workshop users.",
            15, dp(55)
        ))

        menu_items = [
            ("Engineering Calculator", "calculator"),
            ("Unit Converter", "converter"),
            ("Workshop Tools Guide", "tools"),
            ("Maintenance Guide", "maintenance"),
            ("Workshop Safety", "safety"),
            ("Measurement Guide", "measurement")
        ]

        for text, screen_name in menu_items:
            layout.add_widget(make_button(
                text,
                lambda instance, name=screen_name: self.open_screen(name),
                dp(52)
            ))

        layout.add_widget(make_label(
            "ICT Project | Mechanical Engineering | Semester 1",
            12, dp(35)
        ))
        screen.add_widget(layout)
        return screen

    def go_home(self, instance):
        self.manager.current = "home"

    def open_screen(self, screen_name):
        self.manager.current = screen_name

    # -------------------- CALCULATOR PAGE --------------------

    def create_calculator_screen(self):
        screen = self.create_page("calculator", "Engineering Calculator")
        c = screen.content

        c.add_widget(make_label("Select a calculation:", 17))
        options = [
            ("Force (F = mass x acceleration)", self.force_popup),
            ("Pressure (P = force / area)", self.pressure_popup),
            ("Density (density = mass / volume)", self.density_popup),
            ("Rectangle Area (length x width)", self.area_popup),
            ("Cylinder Volume (pi x r x r x h)", self.volume_popup)
        ]
        for title, function in options:
            c.add_widget(make_button(title, function, dp(55)))
        return screen

    def show_result(self, title, message):
        popup = Popup(
            title=title,
            content=make_label(message, 17, dp(100)),
            size_hint=(0.85, 0.35)
        )
        popup.open()

    def calculation_popup(self, title, hints, formula, answer_unit, operation):
        box = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        box.add_widget(make_label(formula, 15, dp(42)))
        fields = []
        for hint in hints:
            field = make_input(hint)
            fields.append(field)
            box.add_widget(field)

        def calculate(instance):
            try:
                values = [float(field.text) for field in fields]
                result = operation(*values)
                self.show_result("Calculation Result",
                                 f"Result: {result:.4f} {answer_unit}")
            except ValueError as error:
                self.show_result("Input Error", str(error) or
                                 "Please enter valid numbers in all fields.")

        box.add_widget(make_button("Calculate", calculate))
        popup = Popup(title=title, content=box, size_hint=(0.9, 0.65))
        popup.open()

    def force_popup(self, instance):
        self.calculation_popup(
            "Force Calculator",
            ["Mass in kg", "Acceleration in m/s²"],
            "Formula: Force = mass x acceleration",
            "N", calculate_force
        )

    def pressure_popup(self, instance):
        self.calculation_popup(
            "Pressure Calculator",
            ["Force in newtons", "Area in m²"],
            "Formula: Pressure = force / area",
            "Pa", calculate_pressure
        )

    def density_popup(self, instance):
        self.calculation_popup(
            "Density Calculator",
            ["Mass in kg", "Volume in m³"],
            "Formula: Density = mass / volume",
            "kg/m³", calculate_density
        )

    def area_popup(self, instance):
        self.calculation_popup(
            "Rectangle Area",
            ["Length in metres", "Width in metres"],
            "Formula: Area = length x width",
            "m²", rectangle_area
        )

    def volume_popup(self, instance):
        self.calculation_popup(
            "Cylinder Volume",
            ["Radius in metres", "Height in metres"],
            "Formula: Volume = pi x radius² x height",
            "m³", cylinder_volume
        )

    # -------------------- CONVERTER PAGE --------------------

    def create_converter_screen(self):
        screen = self.create_page("converter", "Unit Converter")
        c = screen.content
        c.add_widget(make_label("Enter a value and choose a conversion.", 15))

        self.converter_value = make_input("Enter numeric value")
        c.add_widget(self.converter_value)

        self.converter_options = [
            "mm to cm", "cm to mm", "mm to m", "m to mm",
            "inch to mm", "mm to inch", "kg to g", "g to kg",
            "kg to tonne", "tonne to kg", "C to F", "F to C"
        ]
        for option in self.converter_options:
            c.add_widget(make_button(
                option,
                lambda instance, selected=option: self.do_conversion(selected),
                dp(43)
            ))
        return screen

    def do_conversion(self, unit):
        try:
            value = float(self.converter_value.text)
            if unit in ["mm to cm", "cm to mm", "mm to m",
                        "m to mm", "inch to mm", "mm to inch"]:
                answer = convert_length(value, unit)
            elif unit in ["kg to g", "g to kg", "kg to tonne", "tonne to kg"]:
                answer = convert_mass(value, unit)
            else:
                answer = convert_temperature(value, unit)
            self.show_result("Conversion Result",
                             f"{value:g} ({unit}) = {answer:.4f}")
        except ValueError:
            self.show_result("Input Error", "Please enter a valid number.")

    # -------------------- INFORMATION PAGES --------------------

    def add_information(self, screen_name, title, items):
        screen = self.create_page(screen_name, title)
        for heading, description in items:
            screen.content.add_widget(make_label(
                f"[b]{heading}[/b]\n{description}",
                15, dp(105)
            ))
        return screen

    def create_tools_screen(self):
        items = [
            ("Vernier Caliper",
             "A measuring instrument used to measure outside, inside and depth dimensions accurately."),
            ("Micrometer Screw Gauge",
             "A precision instrument used to measure small thicknesses and diameters."),
            ("Steel Rule",
             "A simple measuring tool used for measuring length and drawing straight lines."),
            ("Try Square",
             "Used to check and mark right angles on a workpiece."),
            ("Spanner",
             "Used to tighten or loosen nuts and bolts."),
            ("Hacksaw",
             "A hand tool used for cutting metal and other suitable materials."),
            ("File",
             "Used to remove small amounts of material and smooth a workpiece.")
        ]
        return self.add_information("tools", "Workshop Tools Guide", items)

    def create_maintenance_screen(self):
        items = [
            ("Lubrication",
             "Apply the correct lubricant at recommended points to reduce friction and wear."),
            ("Cleaning",
             "Remove dust, chips, oil spills and dirt from machines after use."),
            ("Inspection",
             "Check belts, bolts, guards and visible machine parts for damage or looseness."),
            ("Tightening",
             "Check and tighten loose fasteners using the correct tool."),
            ("Record Keeping",
             "Write down inspection dates, problems found and maintenance performed."),
            ("Electrical Safety",
             "Switch off and isolate equipment before maintenance. Only qualified people should work on electrical systems.")
        ]
        return self.add_information("maintenance", "Maintenance Guide", items)

    def create_safety_screen(self):
        items = [
            ("Wear protective equipment",
             "Use suitable safety glasses, footwear and other required protective equipment."),
            ("Avoid loose clothing",
             "Keep loose clothing, jewellery and long hair away from rotating machinery."),
            ("Use the correct tool",
             "Choose the right tool for the job and check that it is in good condition."),
            ("Keep the workplace clean",
             "Remove unnecessary objects and clean spills to reduce slipping and tripping."),
            ("Do not touch moving parts",
             "Never reach into or adjust a machine while it is running."),
            ("Follow instructions",
             "Follow workshop rules and ask the instructor when unsure.")
        ]
        return self.add_information("safety", "Workshop Safety Guide", items)

    def create_measurement_screen(self):
        items = [
            ("Vernier Caliper",
             "Main parts include the main scale, vernier scale, fixed jaw, movable jaw, depth rod and locking screw. It can measure external, internal and depth dimensions."),
            ("Micrometer Screw Gauge",
             "Main parts include the frame, anvil, spindle, sleeve, thimble and ratchet. It is used for precise measurement of small dimensions."),
            ("Measurement Tip",
             "Clean the instrument and workpiece before measuring. Keep the instrument aligned correctly and read the scale carefully."),
            ("Good Practice",
             "Check the instrument zero before use. Record the value with the correct unit and avoid applying excessive force.")
        ]
        return self.add_information("measurement", "Measurement Guide", items)


if __name__ == "__main__":
    WorkshopAssistantApp().run()
