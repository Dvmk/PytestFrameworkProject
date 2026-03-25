import configparser
import os

config = configparser.RawConfigParser()

# Get current file location
current_dir = os.path.dirname(os.path.abspath("./Configurations/config.ini"))

# Go to project root
project_dir = os.path.dirname(current_dir)

# Build config file path
config_path = os.path.join(project_dir, "Configurations", "config.ini")

config.read(config_path)

class ReadConfig:

    @staticmethod
    def getapplicationurl():
        url = config.get("common info", "baseurl")
        return url

    @staticmethod
    def getusername():
        username = config.get("common info", "useremail")
        return username

    @staticmethod
    def getpassword():
        password = config.get("common info", "password")
        return password



