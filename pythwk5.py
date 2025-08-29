#ASSIGNMENT 1

class ElectronicDevice:
    """Base class for all electronic devices"""
    
    def __init__(self, brand, model, power_source):
        self.brand = brand
        self.model = model
        self.power_source = power_source
        self.is_powered_on = False
    
    def power_on(self):
        if not self.is_powered_on:
            self.is_powered_on = True
            return f"{self.brand} {self.model} is now powered on! ⚡"
        return "Device is already on!"
    
    def power_off(self):
        if self.is_powered_on:
            self.is_powered_on = False
            return f"{self.brand} {self.model} is now powered off! 🔌"
        return "Device is already off!"
    
    def get_device_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Power Source: {self.power_source}"


class Smartphone(ElectronicDevice):
    """Smartphone class inheriting from ElectronicDevice"""
    
    def __init__(self, brand, model, storage_gb, ram_gb, camera_mp, os="Android"):
        super().__init__(brand, model, "Battery")
        self.storage_gb = storage_gb
        self.ram_gb = ram_gb
        self.camera_mp = camera_mp
        self.os = os
        self.battery_level = 100
        self.apps_installed = []
    
    def install_app(self, app_name):
        if app_name not in self.apps_installed:
            self.apps_installed.append(app_name)
            return f"📱 {app_name} installed successfully!"
        return f"{app_name} is already installed!"
    
    def uninstall_app(self, app_name):
        if app_name in self.apps_installed:
            self.apps_installed.remove(app_name)
            return f"🗑️ {app_name} uninstalled successfully!"
        return f"{app_name} is not installed!"
    
    def take_photo(self):
        if self.is_powered_on and self.battery_level > 0:
            self.battery_level -= 2
            return f"📸 Photo taken with {self.camera_mp}MP camera! Battery: {self.battery_level}%"
        return "Cannot take photo. Phone is off or battery is dead!"
    
    def charge_battery(self, percentage):
        if self.battery_level < 100:
            self.battery_level = min(100, self.battery_level + percentage)
            return f"🔋 Battery charged to {self.battery_level}%"
        return "Battery is already full!"
    
    def get_specs(self):
        specs = f"""
📱 {self.brand} {self.model} Specifications:
   OS: {self.os}
   Storage: {self.storage_gb}GB
   RAM: {self.ram_gb}GB
   Camera: {self.camera_mp}MP
   Battery: {self.battery_level}%
   Apps Installed: {len(self.apps_installed)}
        """
        return specs


class GamingSmartphone(Smartphone):
    """Specialized smartphone for gaming"""
    
    def __init__(self, brand, model, storage_gb, ram_gb, camera_mp, gpu_model, refresh_rate_hz):
        super().__init__(brand, model, storage_gb, ram_gb, camera_mp, "Android Gaming Edition")
        self.gpu_model = gpu_model
        self.refresh_rate_hz = refresh_rate_hz
        self.gaming_mode = False
    
    def enable_gaming_mode(self):
        self.gaming_mode = True
        return "🎮 Gaming mode enabled! Performance boosted!"
    
    def disable_gaming_mode(self):
        self.gaming_mode = False
        return "Gaming mode disabled!"
    
    def play_game(self, game_name):
        if game_name in self.apps_installed:
            battery_drain = 5 if self.gaming_mode else 8
            self.battery_level = max(0, self.battery_level - battery_drain)
            return f"🎯 Playing {game_name}! Battery: {self.battery_level}%"
        return f"❌ {game_name} not installed!"
    
    def get_specs(self):
        base_specs = super().get_specs()
        gaming_specs = f"""
   GPU: {self.gpu_model}
   Refresh Rate: {self.refresh_rate_hz}Hz
   Gaming Mode: {'Enabled' if self.gaming_mode else 'Disabled'}
        """
        return base_specs + gaming_specs
    
    