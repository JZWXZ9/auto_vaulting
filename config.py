class Config:
    def __init__(self) -> None:
        self.__start = 0
        self.__target_epoch = 0
        self.file_path: str = r"D:\G\sdasd\.minecraft\versions\1.21-Fabric 0.16.0\logs\latest.log"
        self.changed_time_1: int = 1
        self.changed_time_2: int = 3
        self.__position: list[int] = [-433, -16, 233]
        self.__facing: list[int] = [0, 0]
        self.MAXNUMBER: int = 144
        self.__prefix: str = "bot_"
        self.__name:str = "vault"

    def init_config(self):
        self.start = int(input("Please enter the start number:"))
        self.target_epoch = int(input("Please enter the target epoch:"))

    @property
    def start(self) -> int:
        return self.__start

    @start.setter
    def start(self, value: int) -> None:
        self.__start = value

    @property
    def target_epoch(self) -> int:
        return self.__target_epoch

    @target_epoch.setter
    def target_epoch(self, value: int) -> None:
        self.__target_epoch = value

    @property
    def position(self) -> str:
        result: str = " "
        for i in self.__position:
            result += str(i)
            result += " "
        return result

    @property
    def facing(self) -> str:
        result: str = " "
        for i in self.__facing:
            result += str(i)
            result += " "
        return result

    @property
    def name(self) -> str:
        return self.__name

    @property
    def name_with_prefix(self) -> str:
        return self.__prefix + self.name


def main():
    config = Config()
    print(config.position)

if __name__ == "__main__":
    main()